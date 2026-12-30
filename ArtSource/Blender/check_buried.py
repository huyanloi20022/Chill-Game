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
from mathutils.bvhtree import BVHTree
tree=BVHTree.FromObject(land,b.context.evaluated_depsgraph_get())
for key in buried+walk:
 o=b.data.objects[key[0]]
 mat=np.array(o.matrix_world)
 pts=cache[o.data.name]@mat[:3,:3].T+mat[:3,3]
 print(key,round(max(p[2]-tree.ray_cast((p[0],p[1],10),(0,0,-1))[0].z for p in pts),3))
slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
print('SLOPE',slope.max(),np.unravel_index(slope.argmax(),slope.shape),slope[105:135,128:193].max(),'min height',z[105:135,128:193].min())
print('missing',[i.name for i in b.data.images if i.source=='FILE' and not i.packed_file and not os.path.exists(b.path.abspath(i.filepath))])
print('triangles',sum(len(o.data.loop_triangles) for o in rocks))
print('CAM',[(o.name,round(float(o.location.z-ground(o.location.x,o.location.y)),2)) for o in s.objects if o.type=='CAMERA'])

