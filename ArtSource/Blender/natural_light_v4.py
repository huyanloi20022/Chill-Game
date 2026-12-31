import bpy as b, math
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'NaturalLightV4';P.mkdir(exist_ok=True)
s=b.context.scene
for name in ('Reeds fill','Reeds rim'):
 o=s.objects[name];l=o.data
 assert l.type=='AREA' and l.users==1
 b.data.objects.remove(o,do_unlink=True)
 b.data.lights.remove(l)
sun=s.objects['Sun']
sun.rotation_euler.x=math.radians(61)
sun.data.energy=3.6
sun.data.color=(1,.93,.81)
sun.data.angle=math.radians(3.2)
s.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.84
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_NaturalStage.blend'))
from mathutils import Vector
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
s.cycles.samples=12;s.cycles.use_denoising=True
s.render.resolution_percentage=100;s.render.resolution_x=704;s.render.resolution_y=396
for view in ['Camera','High']:
 if view=='High':
  s.camera.location=(0,-7,8)
  s.camera.rotation_euler=(Vector((.4,3,2))-s.camera.location).to_track_quat('-Z','Y').to_euler()
  s.camera.data.lens=34
 s.render.filepath=str(P/(view+'.png'))
 b.ops.render.render(write_still=True)
