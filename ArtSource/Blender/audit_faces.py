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
 if i!=7:continue
 b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 for cx,cy in [(337,117),(342,120),(340,121),(350,124)]:
  ray=cam.rotation_euler.to_quaternion()@Vector(((cx+.5-220)/440*36/38,(130-cy-.5)/440*36/38,-1))
  hit,p,n,idx,obj,mat=s.ray_cast(dg,cam.location,ray)
  print('HIT',cx,cy,obj.name,idx,round(ray.dot(n),3),tuple(round(a,3) for a in p))
 from collections import Counter
 count=Counter()
 for cy in range(99,151):
  for cx in range(300,390):
   ray=cam.rotation_euler.to_quaternion()@Vector(((cx+.5-220)/440*36/38,(130-cy-.5)/440*36/38,-1))
   hit,p,n,idx,obj,mat=s.ray_cast(dg,cam.location,ray)
   count['back' if hit and ray.dot(n)>0 else 'front' if hit else 'sky']+=1
 print('REGION',count)
import bmesh
total=0;seen=set()
for o in rocks:
 if o.data.name in seen:continue
 seen.add(o.data.name)
 bm=bmesh.new();bm.from_mesh(o.data)
 total+=sum(f.calc_area()<1e-12 for f in bm.faces)
 bm.free()
print('ZERO',total)
