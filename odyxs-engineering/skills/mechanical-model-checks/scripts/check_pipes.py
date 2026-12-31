# Pipe ends on ports, connection graph against the P&ID, overlaps and clearance, over the gimbal range.
#   blender -b model.blend --python-exit-code 1 -P check_pipes.py -- [--pid pid.json] [--controller NAME --max-deg 5]
#       [--clearance-report-only] [--out report.json]
# Conventions: see the mechanical-model-checks SKILL.md. Needs check_clash.py in the same folder.
import json
import math
import pathlib
import sys

import bpy
from mathutils import Vector
from mathutils.geometry import interpolate_bezier

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check_clash import arguments, mesh_data, parts, poses, set_pose  # noqa: E402

END_M = 0.0005
AXIS_DEG = 1.0
DIAMETER_M = 0.0002


def pipes():
    return [o for o in bpy.context.scene.objects
            if o.type == "CURVE" and not o.hide_render and ("start_port" in o or "end_port" in o)]


def centreline(o):
    """World points of the first spline, or None for an unsupported spline type."""
    spline = o.data.splines[0]
    if spline.type == "BEZIER":
        points = []
        for a, b in zip(spline.bezier_points, spline.bezier_points[1:]):
            points += interpolate_bezier(a.co, a.handle_right, b.handle_left, b.co, 24)
    elif spline.type == "POLY":
        points = [Vector(p.co[:3]) for p in spline.points]
    else:
        return None
    clean = [o.matrix_world @ points[0]]
    for p in points[1:]:
        w = o.matrix_world @ p
        if (w - clean[-1]).length > 1e-6:
            clean.append(w)
    return clean


def diameter(o):
    return 2 * o.data.bevel_depth * max(o.matrix_world.to_scale())


def end_errors(o, line):
    errors = []
    for key, point, inward in (("start_port", line[0], line[1] - line[0]), ("end_port", line[-1], line[-2] - line[-1])):
        port = bpy.data.objects.get(str(o.get(key, "")))
        if port is None:
            errors.append(f"{key}: open end (no such port)")
            continue
        gap = (port.matrix_world.translation - point).length
        axis = (port.matrix_world.to_3x3() @ Vector((0, 0, 1))).normalized()
        angle = math.degrees(axis.angle(inward.normalized()))
        if gap > END_M:
            errors.append(f"{port.name}: end is {gap * 1000:.2f} mm off")
        if angle > AXIS_DEG:
            errors.append(f"{port.name}: axis off by {angle:.1f} deg")
        if abs(float(port.get("diameter_m", 0)) - diameter(o)) > DIAMETER_M:
            errors.append(f"{port.name}: diameter {port.get('diameter_m', 0)} m, pipe {diameter(o):.4f} m")
        if str(port.get("fluid", "")) != str(o.get("fluid", "")):
            errors.append(f"{port.name}: fluid {port.get('fluid')!r}, pipe {o.get('fluid')!r}")
    return errors


def self_overlap(line, size):
    """Two centreline samples far apart along the pipe but closer than one diameter."""
    step = size / 4
    samples, travelled = [(0.0, line[0])], 0.0
    for a, b in zip(line, line[1:]):
        length = (b - a).length
        for i in range(1, max(1, math.ceil(length / step)) + 1):
            f = i / max(1, math.ceil(length / step))
            samples.append((travelled + length * f, a.lerp(b, f)))
        travelled += length
    # 1.6 diameters of arc is the shortest half-turn that can bring two points closer than one diameter
    return any(t2 - t1 > 1.6 * size and (p2 - p1).length < size * 0.98
               for i, (t1, p1) in enumerate(samples) for t2, p2 in samples[i + 1:])


def graph_errors(all_pipes, pid_path):
    errors, used = [], {}
    for o in all_pipes:
        for key in ("start_port", "end_port"):
            used.setdefault(str(o.get(key, "")), []).append(o.name)
    for port in (o for o in bpy.context.scene.objects if o.name.startswith("PORT_") and not o.hide_render):
        count = len(used.get(port.name, []))
        if count != 1:
            errors.append(f"{port.name}: {count} lines (expected 1)")
    if not pid_path:
        return errors
    expected = {(frozenset((r["start"], r["end"])), r["fluid"]) for r in json.loads(pathlib.Path(pid_path).read_text(encoding="utf-8"))}
    built = {(frozenset((str(o.get("start_port", "")), str(o.get("end_port", "")))), str(o.get("fluid", ""))) for o in all_pipes}
    errors += [f"missing line: {' - '.join(sorted(k))} ({f})" for k, f in expected - built]
    errors += [f"not in P&ID: {' - '.join(sorted(k))} ({f})" for k, f in built - expected]
    return errors


def spatial(all_pipes):
    """Per pipe: overlapping objects and smallest clearance, ignoring the zone around its own ports."""
    others = parts()
    data = {o.name: mesh_data(o) for o in others + all_pipes}
    out = {}
    for o in all_pipes:
        verts, faces, tree = data[o.name]
        size = diameter(o)
        ports = [p.matrix_world.translation for p in (bpy.data.objects.get(str(o.get(k, ""))) for k in ("start_port", "end_port")) if p]
        hits, clearance, nearest, tight = [], None, None, []
        for other in others + all_pipes:
            if other == o or tree is None or data[other.name][2] is None or o.name in str(other.get("clamps", "")):
                continue
            is_pipe = other.type == "CURVE"
            overlapping = [i for i, _ in tree.overlap(data[other.name][2])
                           if all((sum((verts[v] for v in faces[i]), Vector()) / len(faces[i]) - p).length > size for p in ports)]
            if overlapping:
                hits.append(other.name)
                continue
            if is_pipe and o.get("clamp") and o.get("clamp") == other.get("clamp"):
                continue
            need = max(2 * max(size, diameter(other) if is_pipe else 0), 0.01)
            free = [v for v in verts if all((v - p).length > need for p in ports)]
            gaps = [hit[3] for v in free if (hit := data[other.name][2].find_nearest(v, need))[0] is not None]
            if gaps:
                gap = min(gaps)
                tight.append([other.name, round(gap * 1000, 2), round(need * 1000, 2)])
                if clearance is None or gap < clearance:
                    clearance, nearest = gap, other.name
        out[o.name] = {"overlaps": hits, "tight": tight, "min_clearance_mm": None if clearance is None else round(clearance * 1000, 2), "nearest": nearest}
    return out


def main():
    args = arguments([(("--pid",), {}), (("--clearance-report-only",), {"action": "store_true"})])
    all_pipes = pipes()
    rows, errors = {}, []
    for pitch, yaw in poses(args.max_deg if args.controller else 0):
        set_pose(args.controller, pitch, yaw)
        where = f" at pitch {pitch:.2f} yaw {yaw:.2f}" if args.controller else ""
        found = spatial(all_pipes)
        for o in all_pipes:
            line = centreline(o)
            if line is None or len(line) < 2:
                errors.append(f"{o.name}: unsupported or empty spline")
                continue
            row = rows.setdefault(o.name, {
                "start": o.get("start_port"), "end": o.get("end_port"), "diameter_mm": round(diameter(o) * 1000, 2),
                "fluid": o.get("fluid"), "length_mm": round(sum((b - a).length for a, b in zip(line, line[1:])) * 1000, 1),
                "min_clearance_mm": None, "errors": [], "tight": [],
            })
            problems = end_errors(o, line)
            if self_overlap(line, diameter(o)):
                problems.append("overlaps itself")
            problems += [f"overlaps {name}" for name in found[o.name]["overlaps"]]
            row["errors"] += [p + where for p in problems if not any(e.startswith(p) for e in row["errors"])]
            row["tight"] += [t for t in found[o.name]["tight"] if all(t[0] != x[0] for x in row["tight"])]
            gap = found[o.name]["min_clearance_mm"]
            if gap is not None and (row["min_clearance_mm"] is None or gap < row["min_clearance_mm"]):
                row["min_clearance_mm"] = gap
    set_pose(args.controller, 0, 0)
    errors += graph_errors(all_pipes, args.pid)
    if not all_pipes:
        errors.append("no pipes found (curves with start_port / end_port)")
    for row in rows.values():
        row["pass"] = not row["errors"] and (args.clearance_report_only or not row["tight"])
    failed = bool(errors) or not all(r["pass"] for r in rows.values())
    report = {"pipes": rows, "graph_errors": errors, "result": "FAIL" if failed else "PASS"}
    text = json.dumps(report, indent=1)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
