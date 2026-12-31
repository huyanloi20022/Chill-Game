# Run only in background. Two saved inspection angles from the user's viewport.
from pathlib import Path
import bpy as b
assert b.app.background
s=b.context.scene
D=Path(__file__).resolve().parent
s.render.resolution_percentage=100
s.cycles.samples=8
from mathutils import Quaternion,Vector
cam=s.camera
cam.location=(5.67397,46.40387,2.83592)
cam.rotation_euler=Quaternion((.219245,.224823,-.679714,-.662853)).to_euler()
cam.data.lens=25
s.render.resolution_x=1100;s.render.resolution_y=626
s.render.filepath=str(D.parent/'Previews'/'BankAfter.png')
b.ops.render.render(write_still=True)
from mathutils import Quaternion,Vector
cam=s.camera
cam.location=(-34.25362,39.83403,11.12086)
cam.rotation_euler=Quaternion((.295779,.181393,-.490311,-.799504)).to_euler()
cam.data.lens=25
s.render.resolution_x=1100;s.render.resolution_y=626
s.render.filepath=str(D.parent/'Previews'/'CliffAfter.png')
b.ops.render.render(write_still=True)
