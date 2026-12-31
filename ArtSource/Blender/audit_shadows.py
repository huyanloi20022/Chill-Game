from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'audit_exact.py').read_text())
from mathutils import Vector
cam=s.objects['Master | reference overlay'];s.camera=cam
cam.data.lens=38
w,h=440,260
s.render.resolution_x=w;s.render.resolution_y=h
s.cycles.samples=4
A=np.zeros((5*h,2*w,4),'f')
for i,o in enumerate(o for o in rocks if o.name.startswith('rock_face')):
 x,y,_=o.location
 dx,dy=(0,1) if x<0 else (1,0)
 u,v=x+dx*2.7+dy*6,y+dy*2.7-dx*6
 cam.location=(u,v,max(ground(u,v)+1.55,5.5 if i<2 else 2.1))
 cam.rotation_euler=(Vector((x+dx,y+dy,1.6))-cam.location).to_track_quat('-Z','Y').to_euler()
 if i==0:
  from collections import Counter
  im=b.data.images.load(str(D.parent/'Previews/Contact_side.png'))
  pixels=np.array(im.pixels[:]).reshape(1300,880,4)[::-1,:,:3]
  allhits=Counter()
 b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 sun=s.objects['Sun'].matrix_world.to_quaternion()@Vector((0,0,1))
 crop=pixels[i//2*h:i//2*h+h,i%2*w:i%2*w+w]
 yy,xx=np.where(crop.mean(axis=2)<.13)
 hist=Counter()
 for cy,cx in zip(yy[::12],xx[::12]):
  ray=cam.rotation_euler.to_quaternion()@Vector(((cx+.5-220)/440*36/38,(130-cy-.5)/440*36/38,-1))
  hit,p,n,idx,obj,mat=s.ray_cast(dg,cam.location,ray)
  if not hit:hist['sky']+=1;continue
  blocked=s.ray_cast(dg,p-ray.normalized()*.003,sun)
  kind='rock' if obj.name.startswith('rock_') else obj.name
  if ray.dot(n)>0 or kind.startswith('Lake'):print('CHECK',i,cx,cy,obj.name,p,obj.data.materials[obj.data.polygons[idx].material_index].name,round(ray.dot(n),2))
  hist[(kind if ray.dot(n)<=0 else obj.name,blocked[0],ray.dot(n)>0)]+=1
 allhits.update(hist)
 print('SIDE',i,hist)
print('TOTAL',allhits)
