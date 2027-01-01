# Builds the defective model: one pipe between two ports. blender -b -P make_model.py -- out.blend
import math
import sys

import bpy

END_X = 0.98
bpy.ops.wm.read_factory_settings(use_empty=True)
for name, x, turn in (("PORT_A", 0.0, 90), ("PORT_B", 1.0, -90)):
    port = bpy.data.objects.new(name, None)
    port.location, port.rotation_euler = (x, 0, 0), (0, math.radians(turn), 0)
    port["diameter_m"], port["fluid"] = 0.02, "LOX"
    bpy.context.scene.collection.objects.link(port)
curve = bpy.data.curves.new("feed", "CURVE")
curve.dimensions, curve.bevel_depth = "3D", 0.01
spline = curve.splines.new("POLY")
spline.points.add(1)
spline.points[0].co, spline.points[1].co = (0, 0, 0, 1), (END_X, 0, 0, 1)
pipe = bpy.data.objects.new("feed", curve)
pipe["start_port"], pipe["end_port"], pipe["fluid"] = "PORT_A", "PORT_B", "LOX"
bpy.context.scene.collection.objects.link(pipe)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--") + 1])
