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
P=D.parent/'Previews'/'MarshV4';P.mkdir(exist_ok=True)
assert not any(c.name.startswith('V4 |') for c in b.data.collections)
old=next(c for c in b.data.collections if c.name.startswith("02 | Marsh"))
assert old.hide_render and old.hide_viewport and len(old.objects)==15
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
# Distance to actual shallow water via terrain grid, independent of grass mask.
watermask=(z<0)&(x>-26)&(x<19)&(y>12)&(y<81)
dist=np.where(watermask,0.,10.)
for step in range(24):
 e=np.pad(dist,1,constant_values=10)
 dist=np.minimum.reduce([e[1+di:491+di,1+dj:322+dj]+.2*math.hypot(di,dj) for di in (-1,0,1) for dj in (-1,0,1)])
rng=np.random.default_rng(47627)
sources=['TallGrass','Sedge','Cattail'];slugs=['grass_tall_v4','sedge_v4','cattail_v4']
variants=['Young','Mature','Late','Bank','Wild']
points=defaultdict(list);stats=Counter();places=[];nearby=defaultdict(list)
def reserve(u,w):
 return (8.45<w<20.5 and -6.92<u<7.25) or (-1.2<w<=8.45 and abs(u)<1.0+.27*w) or (abs(u)<1.3 and -1.7<w<2.2)
for k,step in [(2,.255),(1,.32),(0,.31)]:
 A,B=np.meshgrid(np.arange(-31.42,31.46,step),np.arange(-11.44,85.22,step))
 A+=rng.uniform(-.4,.4,A.shape)*step;B+=rng.uniform(-.4,.4,B.shape)*step
 for u,w in zip(A.ravel().tolist(),B.ravel().tolist()):
  j=round(w*5+60);i=round(u*5+160)
  if reserve(u,w) or slope[j,i]>[29,24,23][k]:continue
  d=dist[j,i]
  if k==2 and (d>.85 or z[j,i]<-.32 or z[j,i]>.35):continue
  loc,n,face,_=tree.ray_cast((u,w,16),(0,0,-1))
  if loc is None:continue
  h=loc.z;m=float(wet[face]);g=float(den[face])
  f=.5+.19*sin(u*1.74+w*.76+k)+.15*sin(w*2.1-u*.89)+.115*cos(u*3.4+w*3.3)+.13*sin(w*.39-u*.51+1.7*k)
  f=min(1,max(0,f))
  if k==2:
   if not (-.225<h<.185 and d<.76 and flooded(u,w)):continue
   prob=(.16+.83*min(1,max(0,(f-.19)*2.05)))*(.94 if h<.108 else .55)
  elif k==1:
   if h<.012 or h>2.8 or (exc[face]>.5 and (d>1.06 or h>.28)):continue
   prob=min(.94,(.58*max(0,1-d/3.2)+.77*m+.43*reed[face]+.13*g)*(.06+1.27*f**1.5))
  else:
   if h<.14 or exc[face]>.5 or g<.04:continue
   prob=min(.92,g*(.66+1.3*m)*(.10+1.82*f**1.55))
  if rng.random()>prob:continue
  size=float(rng.uniform(.75,1.12))*(1 if k==2 else (.65+.39*min(1,m*1.75+g*.45)))
  if w<8 and abs(u)<5 and k!=2:size*=.72
  radius=[.132,.187,.146][k]*size
  cell=(floor(u*3),floor(w*3))
  if any((u-a)**2+(w-c)**2<(.72*(radius+r))**2 for di in (-1,0,1) for dj in (-1,0,1) for a,c,r in nearby.get((cell[0]+di,cell[1]+dj),())):continue
  if blocked(u,w,h-.035):stats['rock_reject']+=1;continue
  delta=.012;reject=False
  for angle in range(10):
   dx=cos(.2*pi*angle)*radius*1.28;dy=sin(.2*pi*angle)*radius*1.28
   q=tree.ray_cast((u+dx,w+dy,16),(0,0,-1))[0]
   if q is None or blocked(u+dx,w+dy,q.z-.025):reject=True;break
   delta=max(delta,h-(n.x*dx+n.y*dy)/n.z-q.z+.004)
  if reject or delta>.066:stats['margin_reject']+=1;continue
  level=0 if abs(u)<11 and 4<w<24 else (1 if -3<w<33 and abs(u)<19 or k==2 else 2)
  choice=int(rng.choice(5,p=[.21,.28,.055,.24,.215] if m>.37 or k==2 else [.19,.26,.15,.2,.20]))
  yaw=rng.uniform(-pi,pi)
  rot=Vector((0,0,1)).rotation_difference(n)@Quaternion((0,0,1),yaw)
  points[k,choice,level].append(((u,w,h-delta),tuple(rot.to_euler()),(size,size,size)))
  nearby[cell].append((u,w,radius))
  region='back' if w<8 else 'near' if w<23 else 'far' if w>52 else 'west' if u<0 else 'east'
  stats[sources[k]+'_'+region]+=1
  places.append((k,u,w,h,d,m,size,delta))
print('COUNTS',stats,flush=True)
assert all(any(key[0]==k for key in points) for k in range(3))
np.savetxt(P/'planting.csv',np.array(places),fmt='%.5f',delimiter=',',header='species_0Tall_1Sedge_2Cattail,x,y,terrainZ,waterDistance,moisture,scale,rootInset')
def collection(name):
 c=b.data.collections.new(name);s.collection.children.link(c);return c
library=collection('V4 | Source meshes');library.hide_render=True;library.hide_viewport=True
template=next(o for o in s.objects if o.name.startswith('Scatter grass_medium_02') and o.modifiers).modifiers[0].node_group
for k,name in enumerate(sources):
 col=collection('V4 | '+name)
 path=D.parent/'Models'/'HappyGame'/slugs[k]/(slugs[k]+'_4k.blend')
 with b.data.libraries.load(str(path),link=False) as (src,dst):
  dst.objects=[q for q in src.objects if q.startswith(name+'_') and '_LOD' in q]
 assert len(dst.objects)==15
 for src in dst.objects:
  src.location=(0,0,0);src.hide_viewport=False;src.hide_render=False
  library.objects.link(src)
  src.hide_set(False)
  variant=variants.index(src.name.split('_')[1]);level=int(src.name.split('_LOD')[1][0])
  rows=points.get((k,variant,level))
  if not rows:continue
  pos,rot,scale=zip(*rows)
  mesh=b.data.meshes.new('Points '+src.name);mesh.from_pydata(pos,[],[])
  for key,values in [('Rotation',rot),('Scale',scale)]:
   attr=mesh.attributes.new(key,'FLOAT_VECTOR','POINT')
   attr.data.foreach_set('vector',np.array(values,'f').ravel())
  mesh.update()
  obj=b.data.objects.new('V4 • '+src.name,mesh);col.objects.link(obj)
  mod=obj.modifiers.new('Wetland V4','NODES');group=template.copy();group.name='Instance '+src.name
  next(a for a in group.nodes if a.type=='OBJECT_INFO').inputs['Object'].default_value=src
  mod.node_group=group
s['Marsh_V4']=json.dumps(dict(stats))
b.context.view_layer.update()
s.camera=s.objects['Master | reference overlay']
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_MarshV4.blend'),relative_remap=True)
