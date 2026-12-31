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
assert [len(pattern[k]) for k in ('Rush','Sedge','Cattail')]==[46014,20517,226]
variants=['Young','Mature','Late','Bank','Wild']
stats={}
sources=b.data.collections['V4 | Source meshes']
# Reuse a point instancing node tree. No legacy plant is appended.
template=next(o for o in s.objects if o.name.startswith('V4 • ')).modifiers[0].node_group.copy()
for ob in list(s.objects):
 if ob.name.startswith('V4 • '):
  mesh=ob.data;group=ob.modifiers[0].node_group
  b.data.objects.remove(ob,do_unlink=True)
  if not mesh.users:b.data.meshes.remove(mesh)
  if not group.users:b.data.node_groups.remove(group)
lib=b.data.collections.get('V4 | Foreground sources')
if lib:
 for ob in list(lib.objects):
  mesh=ob.data;b.data.objects.remove(ob,do_unlink=True)
  if not mesh.users:b.data.meshes.remove(mesh)
 b.data.collections.remove(lib)
for k,(key,nm) in enumerate([('Rush','TallGrass'),('Sedge','Sedge'),('Cattail','Cattail')]):
 col=b.data.collections['V4 | '+nm]
 rows=pattern[key];a,c=rows[:,:2].T
 lod=np.where(((a*a+(c-7)**2)<65)|((a+13)**2+(c-63)**2<30),0,np.where((c<22)&(abs(a)<17) | (k==2),1,2))
 groups=defaultdict(list)
 for ix,(u,w,h,_,__,yaw,sx,sy,sz,variant,oldheight) in enumerate(rows):
  loc,normal,*_=tree.ray_cast((u,w,16),(0,0,-1))
  rot=Vector((0,0,1)).rotation_difference(normal)@Quaternion((0,0,1),yaw)
  groups[int(variant),int(lod[ix])].append((ix,tuple(rot.to_euler())))
 for (var,level),pairs in groups.items():
  src=sources.objects[nm+'_'+variants[var]+'_LOD'+str(level)]
  idx=np.array([p[0] for p in pairs]);subset=rows[idx]
  dims=np.array(src.dimensions)
  height=max(pt.co.z for pt in src.data.vertices)
  xy=[.51,.53,.48][k]/np.mean(dims[:2])
  scale=subset[:,6:9].copy()
  scale[:,:2]*=np.clip(xy,.45,1.04)
  scale[:,2]*=subset[:,10]/height*[1.09,1.02,.99][k]
  mesh=b.data.meshes.new('Positions '+src.name)
  mesh.from_pydata(subset[:,:3].tolist(),[],[])
  for field,values in [('Rotation',[p[1] for p in pairs]),('Scale',scale)]:
   layer=mesh.attributes.new(field,'FLOAT_VECTOR','POINT')
   layer.data.foreach_set('vector',np.asarray(values,'f').ravel())
  mesh.attributes.new('layout_id','INT','POINT').data.foreach_set('value',idx.astype('i'))
  mesh.update()
  obj=b.data.objects.new('V4 • '+src.name,mesh);col.objects.link(obj)
  group=template.copy();group.name='Instance '+src.name
  next(n for n in group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value=src
  obj.modifiers.new('Wetland V4','NODES').node_group=group
 stats[nm]=len(rows)
b.data.node_groups.remove(template)
if 'Master_foreground_detail' in s:del s['Master_foreground_detail']
s['Marsh_V4']=json.dumps(stats)
s['Planting reference']='Wetlands360 | 66757 XYZ | V4 instances'
s.camera=s.objects['Master | reference overlay']
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
print('PLACED',stats,flush=True)
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_LayoutStage.blend'),relative_remap=True)
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'WetlandLayoutV4'
code=(D/'audit_wetlands.py').read_text(encoding='utf-8-sig')
import bpy as b,numpy as np
from mathutils import Vector
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith("Shore"))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):return z[round(y*5+60),round(x*5+160)]
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
s.cycles.samples=6;s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.resolution_x=960;s.render.resolution_y=540
s.render.filepath=str(P/'Master.png')
b.ops.render.render(write_still=True)
s.render.resolution_x=640;s.render.resolution_y=360
exec(code[code.index('for ex,ey'):code.index("exec((D/'audit_banks")].replace("Wetlands_",""))
