import bpy as b
from pathlib import Path
from mathutils import Vector
s=b.context.scene;cam=s.camera;P=Path(__file__).parent.parent/'Previews'/'MarshV4'
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True;s.cycles.samples=12;s.cycles.use_denoising=True;s.render.resolution_percentage=100
s.render.resolution_x=960;s.render.resolution_y=540
for eye,tar,key in [((-11,23,1.38),(-16.5,19.8,.52),'Near'),((0,70,1.7),(-1,76,.45),'Far'),((9,38,1.6),(4.1,41.2,.4),'Middle')]:
 cam.location=eye;cam.data.lens=37
 cam.rotation_euler=(Vector(tar)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/(key+'.png'));b.ops.render.render(write_still=True)
