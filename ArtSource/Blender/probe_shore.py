import bpy as b, numpy as np,math,os,json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D=Path(__file__).resolve().parent
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith('Shore'))
deps=b.context.evaluated_depsgraph_get()
me=land.evaluated_get(deps).data
v=np.empty((157290,3),'f');me.vertices.foreach_get('co',v.ravel())
x,y,z=v.T.reshape(3,490,321)
def attr(n):
 a=np.empty(156480,'f');land.data.attributes[n].data.foreach_get('value',a.ravel());return a
den,wet,exc,reed=map(attr,['Grass_Density','Grass_Moisture','Grass_Exclusion','Reed_Suitability'])
slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
zz=np.array([p.center.z for p in me.polygons])
for a,c in [(-.2,-.01),(0,.1),(.1,.3),(.3,.8),(.8,2),(2,8)]:
 mask=(zz>=a)&(zz<c)
 print(a,mask.sum(),np.array([np.percentile(ar[mask],[10,50,90]) for ar in [den,wet,exc,reed]]).round(2).tolist())
print([(o.name,o.location[:],o.bound_box[0][:])for o in s.objects if o.name.startswith('Lake')],x[0,:2],y[:2,0],me.polygons[0].vertices[:])
