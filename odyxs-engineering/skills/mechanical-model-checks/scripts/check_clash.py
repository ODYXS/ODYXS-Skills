# Part clashes over the gimbal range, floating groups and mesh problems.
#   blender -b model.blend --python-exit-code 1 -P check_clash.py -- [--controller NAME --max-deg 5] [--out report.json]
# Conventions: see the mechanical-model-checks SKILL.md.
import argparse
import itertools
import json
import math
import pathlib
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

TOUCH_M = 0.0004


def arguments(extra=None):
    p = argparse.ArgumentParser()
    p.add_argument("--controller")
    p.add_argument("--max-deg", type=float, default=0.0)
    p.add_argument("--out")
    for flags, options in extra or []:
        p.add_argument(*flags, **options)
    return p.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])


def parts():
    return [o for o in bpy.context.scene.objects
            if o.type == "MESH" and not o.hide_render and not o.get("paint")]


def body(o):
    return str(o.get("body", o.name))


def mesh_data(o):
    """World-space vertices, faces and BVH tree of the evaluated object (meshes and bevelled curves)."""
    evaluated = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    mesh = evaluated.to_mesh()
    verts = [evaluated.matrix_world @ v.co for v in mesh.vertices]
    faces = [list(f.vertices) for f in mesh.polygons]
    evaluated.to_mesh_clear()
    return verts, faces, BVHTree.FromPolygons(verts, faces) if faces else None


def poses(max_deg):
    if not max_deg:
        return [(0.0, 0.0)]
    d, m = max_deg / math.sqrt(2), max_deg / 2
    return [(0, 0), (max_deg, 0), (-max_deg, 0), (0, max_deg), (0, -max_deg),
            (d, d), (-d, d), (d, -d), (-d, -d), (m, 0), (0, m)]


def set_pose(name, pitch, yaw):
    if not name:
        return
    controller = bpy.data.objects[name]
    controller["pitch_deg"], controller["yaw_deg"] = float(pitch), float(yaw)
    controller.update_tag()
    bpy.context.view_layer.update()
    bpy.context.scene.frame_set(bpy.context.scene.frame_current)


def inside(point, tree):
    """Strictly inside a closed mesh (ray parity). Catches enclosed parts and flush, coplanar penetrations."""
    if tree.find_nearest(point)[3] <= 1e-4:
        return False
    direction, origin, hits = Vector((0.5477, 0.6031, 0.5801)).normalized(), point, 0
    while (hit := tree.ray_cast(origin, direction)[0]) is not None:
        origin, hits = hit + direction * 1e-6, hits + 1
    return hits % 2 == 1


def penetrates(a, b):
    if a[2].overlap(b[2]):
        return True
    for outer, other in ((a, b), (b, a)):
        # vertices and face centres: flush boxes can share every vertex plane
        verts = other[0] + [sum((other[0][i] for i in f), Vector()) / len(f) for f in other[1]]
        lo = [min(v[i] for v in outer[0]) for i in range(3)]
        hi = [max(v[i] for v in outer[0]) for i in range(3)]
        if any(all(lo[i] < v[i] < hi[i] for i in range(3)) and inside(v, outer[2]) for v in verts):
            return True
    return False


def clashes(objects):
    data = {o.name: mesh_data(o) for o in objects}
    found = []
    for a, b in itertools.combinations(objects, 2):
        if body(a) == body(b) or a.name in str(b.get("clamps", "")) or b.name in str(a.get("clamps", "")):
            continue
        if data[a.name][2] and data[b.name][2] and penetrates(data[a.name], data[b.name]):
            found.append([a.name, b.name])
    return found


def near(a, b):
    if a[2].overlap(b[2]):
        return True
    for tree, verts in ((a[2], b[0]), (b[2], a[0])):
        for v in verts:
            hit = tree.find_nearest(v, TOUCH_M)
            if hit[0] is not None:
                return True
    return False


def floating(objects):
    """Groups inside one rigid body that touch nothing else of it."""
    data = {o.name: mesh_data(o) for o in objects}
    out = {}
    for name in sorted({body(o) for o in objects}):
        left = [o.name for o in objects if body(o) == name and data[o.name][2]]
        groups = []
        while left:
            group = [left.pop()]
            stack = list(group)
            while stack:
                current = stack.pop()
                for other in list(left):
                    if near(data[current], data[other]):
                        left.remove(other)
                        group.append(other)
                        stack.append(other)
            groups.append(group)
        if len(groups) > 1:
            out[name] = sorted(groups, key=len)[:-1]
    return out


def mesh_problems(objects):
    bad = {}
    for o in objects:
        bm = bmesh.new()
        bm.from_mesh(o.data)
        issues = {
            "non_manifold_edges": sum(1 for e in bm.edges if not e.is_manifold),
            "zero_faces": sum(1 for f in bm.faces if f.calc_area() < 1e-12),
            "stray_vertices": sum(1 for v in bm.verts if not v.link_faces),
            "unapplied_scale": int(any(abs(s - 1) > 1e-6 for s in o.scale)),
        }
        bm.free()
        if any(issues.values()):
            bad[o.name] = issues
    return bad


def main():
    args = arguments()
    objects = parts()
    report = {"parts": len(objects), "poses": [], "floating": floating(objects), "mesh_problems": mesh_problems(objects)}
    for pitch, yaw in poses(args.max_deg if args.controller else 0):
        set_pose(args.controller, pitch, yaw)
        report["poses"].append({"pitch": round(pitch, 2), "yaw": round(yaw, 2), "clashes": clashes(objects)})
    set_pose(args.controller, 0, 0)
    failed = bool(report["floating"] or report["mesh_problems"] or any(p["clashes"] for p in report["poses"]))
    report["result"] = "FAIL" if failed else "PASS"
    text = json.dumps(report, indent=1)
    if args.out:
        pathlib.Path(args.out).write_text(text, encoding="utf-8")
    print(text)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
