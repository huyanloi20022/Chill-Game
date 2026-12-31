from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'WetlandLayoutV4'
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
s.cycles.samples=10;s.cycles.use_denoising=True
s.render.resolution_percentage=100;s.render.resolution_x=704;s.render.resolution_y=396
for view in ['Camera','High']:
 if view=='High':
  s.camera.location=(0,-7,8)
  s.camera.rotation_euler=(Vector((.4,3,2))-s.camera.location).to_track_quat('-Z','Y').to_euler()
  s.camera.data.lens=34
 for setting in ['On','Off']:
  for k in ['Reeds rim','Reeds fill']:
   ob=s.objects[k];print(k,ob.data.energy,ob.hide_render,flush=True);ob.hide_render=setting=='Off'
  s.render.filepath=str(P/(view+setting+'.png'))
  b.ops.render.render(write_still=True)
