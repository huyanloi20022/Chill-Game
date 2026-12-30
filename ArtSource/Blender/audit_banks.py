import bpy as b,numpy as np,math,os
from mathutils import Vector
from pathlib import Path
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith('Shore'))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):
 u=x*5+160;w=y*5+60
 i=np.floor(u).astype(int);j=np.floor(w).astype(int)
 a=u-i;c=w-j
 return (1-c)*((1-a)*z[j,i]+a*z[j,i+1])+c*((1-a)*z[j+1,i]+a*z[j+1,i+1])
rocks=[o for o in s.objects if o.name.startswith('rock_')]
air=[];buried=[];walk=[];edge=[];cache={}
for o in rocks:
 if o.data.name not in cache:
  p=np.empty((len(o.data.vertices),3),'f')
  o.data.vertices.foreach_get('co',p.ravel());cache[o.data.name]=p
 mat=np.array(o.matrix_world)
 x,y,h=(cache[o.data.name]@mat[:3,:3].T+mat[:3,3]).T
 d=h-ground(x,y)
 k=(o.name,round(float(x.mean()),1),round(float(y.mean()),1))
 if d.min()>.01:air.append((round(float(d.min()),3),k))
 if d.max()<0:buried.append(k)
 if np.any((abs(x)<6.5)&(y>9)&(y<15)&(d>.1)):walk.append(k)
 if np.any((abs(x)<7.5)&(y>14)&(y<17)&(d>.12)):edge.append(k)
print('AIR',len(air),sorted(air,reverse=True)[:6],'BURIED',len(buried),'WALK',walk[:10],'EDGE',edge[:10])
slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
print('SLOPE',slope.max(),np.unravel_index(slope.argmax(),slope.shape),slope[105:135,128:193].max(),'min height',z[105:135,128:193].min())
print('missing',[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file and not os.path.exists(b.path.abspath(i.filepath))])
print('triangles',sum(len(o.data.loop_triangles) for o in rocks))
print('CAM',[(o.name,round(float(o.location.z-ground(o.location.x,o.location.y)),2)) for o in s.objects if o.type=='CAMERA'])
s.render.use_persistent_data=True
s.cycles.samples=3
s.render.resolution_percentage=100
w,h=460,255
s.render.resolution_x=w;s.render.resolution_y=h
s.camera.data.lens=25
A=np.zeros((4*h,2*w,4),'f')
for i,(x,y,tx,ty) in enumerate([(0,13,0,31),(-5,13,-16,30),(-7,11,-20,13),(-4,10,-13,2),(0,11,0,-5),(4,11,14,4),(7,12,14,18),(6,14,13,29)]):
 cam=s.camera
 cam.location=(x,y,ground(x,y)+1.85)
 cam.rotation_euler=(Vector((tx,ty,1.45))-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(Path(__file__).parent.parent/'Previews'/'Audit_frame.png')
 b.ops.render.render(write_still=True)
 im=b.data.images.load(s.render.filepath)
 a=(3-i//2)*h;c=i%2*w
 A[a:a+h,c:c+w]=np.array(im.pixels[:]).reshape(h,w,4)
 b.data.images.remove(im)
out=b.data.images.new('Audit',2*w,4*h,float_buffer=True)
out.pixels.foreach_set(A.ravel())
s.view_settings.view_transform='Standard'
out.save_render(str(Path(__file__).parent.parent/'Previews'/'Audit_banks.png'),scene=s)
