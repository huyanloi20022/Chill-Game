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
for c in b.data.collections:
 if c.name.startswith(('02 |','Grass |','V4 |')):
  print(c.name,[o.name for o in c.objects if o.name.startswith(('Marsh','Rush','Sedge ','Cattail '))])
for m in b.data.materials:
 if any(k in m.name.lower() for k in ['grass','rush','reed','sedge','cattail','tallgrass','meadow','fresh','ridge']):
  print('MAT',m.name,m.users,[(n.name,[(i.name,round(i.default_value,3)) for i in n.inputs if i.type=='VALUE' and not i.is_linked]) for n in m.node_tree.nodes if n.type=='GROUP'] if m.node_tree else '-')
for a in range(-8,9):
 print('BANK',a,[(round(j*.2-12,1),round(float(z[j,a*5+160]),2)) for j in range(126,159) if -.27<z[j,a*5+160]<.22][::2])
print('legacy',[(o.name,o.users,[m.name for m in o.data.materials]) for o in b.data.objects if o.name.startswith(('Rush ','Sedge ','Cattail '))])
