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
water=next(o for o in s.objects if o.name.startswith('Lake |'))
winv=water.matrix_world.inverted();wtree=BVHTree.FromObject(water,deps)
def flooded(u,w):
 p=wtree.ray_cast(winv@Vector((u,w,10)),(0,0,-1))[0]
 return p is not None and abs((water.matrix_world@p).z)<.03
# Index by world XY and share original BVHs across linked rocks.
bins=defaultdict(list);cache={}
for o in s.objects:
 if not o.name.startswith('rock_'):continue
 ev=o.evaluated_get(deps);mat=o.matrix_world
 bounds=np.array([mat@Vector(c) for c in ev.bound_box])
 (a,c,l),(r,t,h)=bounds.min(0),bounds.max(0)
 key=o.name if len(o.modifiers) else o.data.name
 if key not in cache:cache[key]=BVHTree.FromObject(o,deps)
 inv=mat.inverted()
 data=(a,c,r,t,h,inv,inv.to_3x3()@Vector((0,0,-1)),cache[key])
 for i in range(floor(a),floor(r)+1):
  for j in range(floor(c),floor(t)+1):bins[i,j].append(data)
def blocked(u,w,h):
 for a,c,r,t,top,inv,down,bvh in bins.get((floor(u),floor(w)),()):
  if top<h or not (a<=u<=r and c<=w<=t):continue
  if bvh.ray_cast(inv@Vector((u,w,16)),down,down.length*(16-h))[0] is not None:return True
 return False
def reserve(u,w):
 return abs(u)<6.5 and 9<w<15

from mathutils import Euler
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
a=Counter()
for o in s.objects:
 if not o.name.startswith('V4 • '):continue
 src=next(n for n in o.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
 assert src.name.removeprefix('Sunlit ') in o.name and not o.hide_render
 ref=src.data
 # identify lower root of each connected leaf using material slots
 adj={}
 for f in ref.polygons:
  if f.material_index>4:continue
  p,*rest=f.vertices
  for q in rest:
   adj.setdefault(p,set()).add(q);adj.setdefault(q,set()).add(p)
 roots=[]
 while adj:
  queue=[next(iter(adj))]
  for j in queue:
   if j in adj:queue.extend(adj.pop(j))
  low=min((ref.vertices[i].co.copy() for i in queue),key=lambda v:v.z)
  if low.z<.02:roots.append(low)
 rot=o.data.attributes['Rotation'].data;scale=o.data.attributes['Scale'].data
 for i,vv in enumerate(o.data.vertices):
  p=vv.co
  a[src.name.removeprefix('Sunlit ').split('_')[0]]+=1
  if reserve(p.x,p.y):a['path']+=1
  if blocked(p.x,p.y,p.z):a['rockCenter']+=1
  from mathutils import Matrix;mat=Euler(rot[i].vector).to_matrix()@Matrix.Diagonal(Vector(scale[i].vector))
  for root in roots:
   u,w,h=p+mat@root
   g=tree.ray_cast((u,w,16),(0,0,-1))[0].z
   a['rootSamples']+=1
   if h-g>.001:a['air1mm']+=1
   if h-g>.01:a['air1cm']+=1
   if blocked(u,w,g-.002):a['rockRoot']+=1
print('AUDIT',a,flush=True)
(P/'roots.json').write_text(json.dumps(a,indent=2))
