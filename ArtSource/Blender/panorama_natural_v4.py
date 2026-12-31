from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'NaturalLightV4'
code=(D/'audit_wetlands.py').read_text(encoding='utf-8-sig')
import bpy as b,numpy as np
from mathutils import Vector
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith("Shore"))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):return z[round(y*5+60),round(x*5+160)]
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
import math
cam=s.camera
s.cycles.samples=6;s.cycles.use_denoising=True
s.render.resolution_percentage=100;s.render.resolution_x=480;s.render.resolution_y=270
cam.data.lens=28
cam.location=(0,12,ground(0,12)+1.65)
for deg in range(0,360,30):
 a=math.radians(deg)
 cam.rotation_euler=Vector((math.sin(a),math.cos(a),-.14)).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/f'Eye{deg:03}.png')
 b.ops.render.render(write_still=True)
