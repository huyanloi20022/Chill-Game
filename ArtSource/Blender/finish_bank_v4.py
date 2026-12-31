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
P=D.parent/'Previews'/'BankFinalV4';P.mkdir(exist_ok=True)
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

points=defaultdict(list);stats=Counter(json.loads(s['Marsh_V4']))
places=np.loadtxt(D.parent/'Previews'/'MarshV4'/'planting.csv',delimiter=',').tolist()
assert len(places)==12453
rng=np.random.default_rng(28411)
byname=['TallGrass','Sedge','Cattail'];variants=['Young','Mature','Late','Bank','Wild']
taken=[]
# Plant at two shallow margins, keep west casting lane and east walkway open.
for species,step in [(2,.227),(1,.25),(0,.29)]:
 for a0 in np.arange(-6.5,3.92,step):
  for b0 in np.arange(14.22,17.68,step):
   u,w=a0+rng.uniform(-.084,.084),b0+rng.uniform(-.084,.084)
   left=-6.47<u<-3.65
   if not (left or .42<u<3.89):continue
   if w<14.34 or not flooded(u,w):continue
   # Uneven shoulders, isolated outliers and lower plants on the landward rim.
   gap=min(u+6.47,-3.65-u) if left else min(u-.42,3.89-u)
   if gap<.14+.10*sin(w*6+u*.4) and species==2:continue
   pos,n,face,_=tree.ray_cast((u,w,14),(0,0,-1))
   h=pos.z
   if n.z<.91:continue
   depth=(-.195,.115) if species==2 else ((.037,.186) if species==1 else (.095,.224))
   if not depth[0]<h<depth[1]:continue
   edge=max(0.,min(1.,gap/.78))
   if species==2 and abs(h+.016)>.045+.105*edge+.034*sin(4.5*u+.58*w):continue
   if species==2 and not left and .95<u<1.68 and w<16.02:continue
   f=.57+.26*cos(3.55*u+1.2*w)+.16*sin(5*w-1.4*u)
   if not left and 1.28<u<1.8:f*=.28
   if rng.random()>min(.98,(f+.22)*[.79,.92,1.36][species]):continue
   if any((u-xx)**2+(w-yy)**2<.192**2 for xx,yy in taken):continue
   scale=rng.uniform(.70,1.09)*(.67+.34*edge) if species==2 else rng.uniform(.48,.87)*(.70+.30*edge)
   radius=scale*[.18,.226,.187][species]
   dz=.016
   if blocked(u,w,h-.04):continue
   for angle in range(16):
    dx=radius*cos(angle*pi/8);dy=radius*sin(angle*pi/8)
    q=tree.ray_cast((u+dx,w+dy,14),(0,0,-1))[0]
    if blocked(u+dx,w+dy,q.z-.04):break
    dz=max(dz,h-(n.x*dx+n.y*dy)/n.z-q.z+.007)
   else:
    if dz>.05:continue
    rot=Vector((0,0,1)).rotation_difference(n)@Quaternion((0,0,1),rng.uniform(-pi,pi))
    typ=rng.choice(variants,p=[.23,.26,.04,.29,.18])
    src=b.data.objects[byname[species]+'_'+typ+'_LOD0']
    testpoints=[Vector((u,w,h-dz))+rot@(v.co*scale) for v in src.data.vertices if v.co.z<.012]
    if any(blocked(pt.x,pt.y,tree.ray_cast((pt.x,pt.y,16),(0,0,-1))[0].z-.01) for pt in testpoints):continue
    points[byname[species]+'_'+typ+'_LOD0'].append(((u,w,h-dz),tuple(rot.to_euler()),(scale,)*3))
    stats[byname[species]+'_near']+=1
    taken.append((u,w))
    j,i=round(w*5+60),round(u*5+160)
    dist=min(.2*math.hypot(ii-i,jj-j) for ii in range(i-15,i+16) for jj in range(j-15,j+16) if z[jj,ii]<0)
    places.append((species,u,w,h,dist,wet[face],scale,dz))
print('NEW',Counter(int(p[0]) for p in places[12453:]),stats,flush=True)
assert len(taken)>40
np.savetxt(P/'planting.csv',np.array(places),fmt='%.5f',delimiter=',',header='species_0Tall_1Sedge_2Cattail,x,y,terrainZ,waterDistance,moisture,scale,rootInset')
# Remove only the legacy generators, their single-purpose nodes, sources and materials.
targets=list(old.objects);groups={o.modifiers[0].node_group for o in targets}
legacy={next(n for n in g.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value for g in groups}
assert len(legacy)==15 and all(o.name in {f'{t} {i:02d}' for t in ('Rush','Sedge','Cattail') for i in range(5)} for o in legacy)
meshes={o.data for o in targets+list(legacy)}
materials={m for o in legacy for m in o.data.materials}
for o in targets:b.data.objects.remove(o,do_unlink=True)
b.data.collections.remove(old)
for g in groups:
 if g.users==0:b.data.node_groups.remove(g)
for o in legacy:b.data.objects.remove(o,do_unlink=True)
for me0 in meshes:
 if me0.users==0:b.data.meshes.remove(me0)
for m in materials:
 if m.users==0 and m.name.startswith("Wetland |"):b.data.materials.remove(m)
template=next(o for o in s.objects if o.name.startswith('V4 • Cattail')).modifiers[0].node_group
for key0,rows in points.items():
  src=b.data.objects[key0];col=b.data.collections['V4 | '+key0.split('_')[0]]
  pos,rot,scale=zip(*rows)
  mesh=b.data.meshes.new('Points '+src.name);mesh.from_pydata(pos,[],[])
  for key,values in [('Rotation',rot),('Scale',scale)]:
   attr=mesh.attributes.new(key,'FLOAT_VECTOR','POINT')
   attr.data.foreach_set('vector',np.array(values,'f').ravel())
  mesh.update()
  obj=b.data.objects.new('V4 • Bank '+src.name,mesh);col.objects.link(obj)
  mod=obj.modifiers.new('Wetland V4','NODES');group=template.copy();group.name='Instance '+src.name
  next(a for a in group.nodes if a.type=='OBJECT_INFO').inputs['Object'].default_value=src
  mod.node_group=group

# Only adjust materials embedded in the lake.
for m in b.data.materials:
 tag,_,state=m.name.partition(" | ")
 if tag=='Grass' and state in ('Fresh','Meadow','Ridge'):
  values=dict(Value=1.44,Saturation=.91,Hue=.508,Translucency=.48)
 elif tag in byname and state in ('Fresh','Sun','Shade','Dry'):
  values=dict(Value={'Fresh':.85,'Sun':.935,'Shade':.685,'Dry':.58}[state],Saturation=1.055 if state!='Dry' else 1.,Translucency=.42)
 else:continue
 g=next(n for n in m.node_tree.nodes if n.type=='GROUP')
 for field,vv in values.items():g.inputs[field].default_value=vv
s['Marsh_V4']=json.dumps(dict(stats))
s['Fishing_bank_detail']=len(taken)
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_BankFinal.blend'),relative_remap=True)
