import bpy,numpy as np,math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
s.render.use_persistent_data=True
s.cycles.samples=3
s.render.resolution_percentage=100
def render(name,w,h):
 s.render.resolution_x=w
 s.render.resolution_y=h
 s.render.filepath=str(root/'Previews'/name)
 bpy.ops.render.render(write_still=True)

cam=s.camera
cam.data.type='ORTHO'
cam.data.ortho_scale=58
s.world.color=(.19,.21,.24)
s.objects['Sun'].rotation_euler=(1.12,.55,-.7)
w,h=520,340
canvas=np.zeros((h*4,w*2,4),'f')
for i in range(8):
 ang=i*math.pi/4
 target=Vector((0,27,1))
 cam.location=target+Vector((55*math.sin(ang),-55*math.cos(ang),37))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 render('Orbit_preview.png',w,h)
 im=bpy.data.images.load(s.render.filepath)
 u=(3-i//2)*h
 t=i%2*w
 canvas[u:u+h,t:t+w]=np.array(im.pixels[:]).reshape(h,w,4)
 bpy.data.images.remove(im)
out=bpy.data.images.new('Orbit',w*2,h*4,float_buffer=True)
out.pixels.foreach_set(canvas.ravel())
s.view_settings.view_transform='Standard'
out.save_render(str(root/'Previews/Rocks_360.png'),scene=s)

