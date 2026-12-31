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
from collections import defaultdict,Counter
from mathutils import Quaternion
from math import sin,cos,pi,floor
P=D.parent/'Previews'/'WetlandLayoutV4';P.mkdir(exist_ok=True)
assert not any(c.name.startswith('02 | Marsh') for c in b.data.collections)
assert not any(o.name.startswith(('Rush ','Sedge ','Cattail ','Marsh | ')) for o in b.data.objects)
assert not any(m.name.startswith('Wetland |') for m in b.data.materials)
assert len(b.data.collections['V4 | Source meshes'].objects)==45
assert not any(o.name.startswith(('Rush ','Sedge ','Cattail ','Marsh | ')) for data in [b.data.meshes,b.data.node_groups] for o in data)
print("OLD DATA REMOVED",flush=True)
print('OLD REMOVED',flush=True)
tree=BVHTree.FromObject(land,deps)
pattern=np.load(P/'layout.npz')
for key,nm in [('Rush','TallGrass'),('Sedge','Sedge'),('Cattail','Cattail')]:
 ids=[]
 for obj in s.objects:
  if not obj.name.startswith('V4 • '+nm+'_'):continue
  idx=np.empty(len(obj.data.vertices),'i');obj.data.attributes['layout_id'].data.foreach_get('value',idx)
  xyz=np.empty((len(idx),3),'f');obj.data.vertices.foreach_get('co',xyz.ravel())
  assert np.array_equal(xyz,pattern[key][idx,:3]) and obj.matrix_world.is_identity
  ids.extend(idx.tolist())
 assert sorted(ids)==list(range(len(pattern[key])))
 print('EXACT',nm,len(ids),flush=True)
from pathlib import Path
D=Path(__file__).resolve().parent
code=(D/'audit_hidden.py').read_text(encoding='utf8-sig' if False else 'utf-8-sig')
code=code.replace("P=D.parent/'Previews'","P=D.parent/'Previews'/'WetlandLayoutV4'").replace('replace("Path(__file__).parent.parent","D.parent")','replace("Path(__file__).parent.parent/\'Previews\'","P")')
code=code.replace("s.cycles.samples=6","s.cycles.samples=8")
exec(code.split('from mathutils import Vector')[0].replace('Contact_frame','Palette_frame'))
