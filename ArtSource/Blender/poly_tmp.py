import bpy as b
from pathlib import Path
D=Path(b.data.filepath).parent
import numpy as np, math
from mathutils import Vector,Quaternion
s=b.context.scene
hidden=b.data.collections['02 | Marsh • sedges and cattails']
assert hidden.hide_render and hidden.hide_viewport
exec((D/'audit_exact.py').read_text())
seed=b.data.collections['Grass | source meshes (hidden)']
template=b.data.collections['01 | Grass Medium 01 • Poly Haven'].objects[0].modifiers[0].node_group
rng=np.random.default_rng(502)
pts=np.empty((len(land.data.polygons),3),'f');land.data.polygons.foreach_get('center',pts.ravel())
d=np.array([a.value for a in land.data.attributes['Grass_Density'].data]);ex=np.array([a.value for a in land.data.attributes['Grass_Exclusion'].data]);assert not np.any((d>0)&(ex>0))
X,Y=pts[:,:2].T
front=(abs(X)<8)&(Y>3)&(Y<16)

names=['grass_bermuda_01','grass_medium_02']
for name in names:
 path=D.parent/'Models/PolyHaven'/name/(name+'_4k.blend')
 with b.data.libraries.load(str(path),link=False) as (src,dst):
  dst.objects=[n for n in src.objects if (n.endswith('_geo') or '_geometry_' in n) and 'nodes' not in n]
 models=dst.objects
 small=name==names[0]
 label='03 | Grass Bermuda 01' if small else '04 | Grass Medium 02'
 col=b.data.collections.new(label);s.collection.children.link(col)
 rate=(.48+1.45*(1-d))*(1+front*.8) if small else (.034+d**1.7*.39)*(1+front*.6)
 ids=np.repeat(np.arange(len(d)),np.where((d>0)&(abs(X)<31.6)&(Y> -11.6)&(Y<85.4),np.floor(rate+rng.random(len(d))),0).astype(int))
 x,y=(pts[ids,:2]+rng.uniform(-.095,.095,(len(ids),2))).T
 h=ground(x,y)
 gx=(ground(x+.05,y)-ground(x-.05,y))/.1;gy=(ground(x,y+.05)-ground(x,y-.05))/.1
 choice=rng.integers(0,len(models),len(ids))
 mx=0
 for k,model in enumerate(models):
  seed.objects.link(model);model.location=(0,0,0);model.rotation_euler=(0,0,0)
  rad=max(math.hypot(v.co.x,v.co.y) for v in model.data.vertices);high=max(abs(v.co.z) for v in model.data.vertices)
  arr=[]
  for j in np.where(choice==k)[0]:
   norm=Vector((-gx[j],-gy[j],1)).normalized()
   rot=Vector((0,0,1)).rotation_difference(norm)@Quaternion((0,0,1),rng.random()*math.tau)
   r=rad+high*math.sqrt(max(0,1-norm.z**2));shift=math.hypot(x[j]-X[ids[j]],y[j]-Y[ids[j]])
   scale=min((.39-shift)/r,rng.uniform(1.05,1.72) if small else rng.uniform(.78,1.16)*(.75+.42*d[ids[j]]))
   mx=max(mx,shift+r*scale)
   arr.append(((x[j],y[j],h[j]-.005),tuple(rot.to_euler()),(scale,)*3))
  data=np.array(arr,'f')
  m=b.data.meshes.new('Sites '+model.name);m.from_pydata(data[:,0].tolist(),[],[])
  for idx,key in enumerate(['Rotation','Scale']):
   attr=m.attributes.new(key,'FLOAT_VECTOR','POINT');attr.data.foreach_set('vector',np.ascontiguousarray(data[:,idx+1]).ravel())
  ob=b.data.objects.new('Scatter '+model.name,m);col.objects.link(ob)
  mod=ob.modifiers.new('Grass | instances','NODES');ng=template.copy();next(n for n in ng.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value=model;mod.node_group=ng
 print('PLACED',label,len(models),len(ids),mx,h.min(),flush=True)
b.context.view_layer.update()
assert hidden.hide_render and hidden.hide_viewport
s.render.filepath='//../Previews/PolyGrass_Master.png'
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_PolyGrass.blend'))
