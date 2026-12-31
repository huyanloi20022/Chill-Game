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
P=D.parent/'Previews'/'ForegroundV4';P.mkdir(exist_ok=True)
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
from bpy_extras.object_utils import world_to_camera_view
cam=s.camera
def proj(p):
 co=world_to_camera_view(s,cam,p)
 return co.x,1-co.y
# Composition in normalized Master image coordinates. Keep the left-hand trail open.
def plant(species,ux,w,tip,typ):
 u=(ux-.5)*w/.67
 if any((xx-u)**2+(yy-w)**2<(.175 if species==2 else .14)**2 for xx,yy in taken):return
 p,n,face,_=tree.ray_cast((u,w,14),(0,0,-1))
 if not p or blocked(u,w,p.z-.06):return
 src=b.data.objects[byname[species]+'_'+typ+'_LOD0']
 rot=Vector((0,0,1)).rotation_difference(n)@Quaternion((0,0,1),rng.uniform(-pi,pi))
 peak=rot@max(src.data.vertices,key=lambda v:v.co.z).co
 lo=.25;hi=1.79 if species==1 else 1.45
 for j in range(13):
  mid=(lo+hi)*.5
  if proj(p+peak*mid)[1]<tip:hi=mid
  else:lo=mid
 scale=(lo+hi)*.5
 dz=.015
 for v0 in src.data.vertices:
  if v0.co.z>.016:continue
  pt=p+rot@(v0.co*scale)
  ht=tree.ray_cast((pt.x,pt.y,16),(0,0,-1))[0].z
  if blocked(pt.x,pt.y,ht-.01):return
  dz=max(dz,pt.z-ht+.012)
 if dz>.053:return
 points[src.name].append(((u,w,p.z-dz),tuple(rot.to_euler()),(scale,)*3))
 stats[byname[species]+'_back']+=1
 taken.append((u,w))
 places.append((species,u,w,p.z,-1,wet[face],scale,dz))
for ux,w,t,idx in [(.47,2.55,.815,0),(.53,1.91,.77,3),(.58,3.22,.675,1),(.62,2.37,.735,0),(.665,1.81,.86,0),(.70,3.24,.74,3),(.75,2.07,.82,0),(.79,2.72,.78,1),(.85,1.65,.875,0),(.88,2.39,.744,3),(.94,3.08,.705,0),(.965,1.95,.799,0),(.59,1.42,.926,0),(.84,3.55,.84,0),(.72,1.29,.93,3)]:
 plant(2,ux,w,t,variants[idx])
for species,step in [(1,.17),(0,.217)]:
 for w0 in np.arange(1.03,4.22,step):
  for u0 in np.arange(-1.15,3.12,step):
   w=w0+rng.uniform(-.093,.093);u=u0+rng.uniform(-.097,.097);ux=.5+u*.67/w
   if not .36+.032*sin(2*w)<ux<1.07 or rng.random()<.15:continue
   tip=.78+.041*sin(ux*24+w*.55)+rng.uniform(-.061,.076)+(.012 if species==1 else .04)
   if w<1.57:tip+=.045
   if ux<.49:tip=max(.782,tip)
   plant(species,ux,w,tip,rng.choice(['Mature','Bank','Wild','Young']))
print('NEW',Counter(int(p[0]) for p in places[12453:]),stats,flush=True)
assert len(taken)>40
np.savetxt(P/'planting.csv',np.array(places),fmt='%.5f',delimiter=',',header='species_0Tall_1Sedge_2Cattail,x,y,terrainZ,waterDistance_minus1Foreground,moisture,scale,rootInset')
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
# Local growth tint for sunlit foreground leaves.
leafmats={}
for ob in list(s.objects):
 if not ob.name.startswith("V4 • Bank "):continue
 info=next(n for n in ob.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO')
 source=info.inputs['Object'].default_value
 local=source.copy();local.data=source.data.copy()
 local.name='Sunlit '+source.name
 local.asset_clear()
 local.data.name=local.name
 lib=b.data.collections.get('V4 | Foreground sources')
 if lib is None:
  lib=b.data.collections.new('V4 | Foreground sources');s.collection.children.link(lib)
  lib.hide_render=True;lib.hide_viewport=True
 lib.objects.link(local)
 for slot in range(3):
  m=source.data.materials[slot]
  if m not in leafmats:
   mm=m.copy();mm.name='Bank '+m.name
   grp=next(n for n in mm.node_tree.nodes if n.type=='GROUP')
   grp.inputs['Hue'].default_value+=.023
   grp.inputs['Saturation'].default_value=1.35
   grp.inputs['Translucency'].default_value=.32
   leafmats[m]=mm
  local.data.materials[slot]=leafmats[m]
 info.inputs['Object'].default_value=local
# Warm raking light over the foreground only, preserving the lake world.
for label,at,target,watts,size,color in [('Reeds rim',(-1.2,5.35,5.85),(1,2.6,2.6),195,3.2,(1,.95,.78)),('Reeds fill',(3.8,.1,5.1),(1,2.4,2.7),73,4.3,(.88,.96,1))]:
 light=b.data.lights.new(label,'AREA');light.energy=watts;light.shape='DISK';light.size=size;light.color=color
 light.spread=1.85
 ob=b.data.objects.new(label,light);s.collection.objects.link(ob);ob.location=at
 ob.rotation_euler=(Vector(target)-Vector(at)).to_track_quat('-Z','Y').to_euler()
s['Marsh_V4']=json.dumps(dict(stats))
s['Master_foreground_detail']=len(taken)
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_Foreground.blend'),relative_remap=True)
s.render.filepath=str(P/'Preview3.png')
s.render.resolution_percentage=100;s.render.resolution_x=960;s.render.resolution_y=540
s.cycles.samples=7;s.cycles.use_denoising=True
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
b.ops.render.render(write_still=True)
