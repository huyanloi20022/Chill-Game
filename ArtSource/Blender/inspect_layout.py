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
tree=BVHTree.FromObject(land,deps)
data=np.load(D.parent/'Previews'/'WetlandLayoutV4'/'layout.npz')
for name,rows in data.items():
 delta=[tree.ray_cast((a,c,16),(0,0,-1))[0].z-h for a,c,h in rows[:,:3]]
 print(name,np.percentile(delta,[0,1,50,99,100]).round(5), 'close',len([1 for a,c in rows[:,:2] if abs(a)<6 and 0<c<10]))
print([(c.name,len(c.objects)) for c in b.data.collections if 'V4' in c.name])
print([(o.name,o.data.lens)for o in s.objects if o.type=='CAMERA'])
