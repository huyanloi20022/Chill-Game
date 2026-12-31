from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'roots_layout_v4.py').read_text(encoding='utf-8-sig').split('def reserve')[0].replace('WetlandLayoutV4','GrassFinish'))
m=land.data
c=np.empty((len(den)*4,4),'f');m.attributes['Grass_Plan'].data.foreach_get('color',c.ravel())
gray=(c[::4,:3].round(2)==np.array([.09,.11,.10],dtype='f')).all(1)
pts=np.empty((len(den),3),'f');m.polygons.foreach_get('center',pts.ravel())
seed=b.data.collections['Grass | source meshes (hidden)']

from mathutils import Euler
u,w=pts[:,:2].T
sl=np.maximum.reduce([slope[:-1,:-1],slope[1:,1:],slope[1:,:-1],slope[:-1,1:]]).ravel()
far=attr('Far_Bank')
rim=np.isin(np.arange(len(den)),np.load(P.parent/'RockMeadow'/'filled.npy'))
protect=((abs(u)<9.5)&(w<21)&(w>-3))|((u>12)&(w>46)&(w<63))|(exc>0)|(den<=0)|(sl>=30)|(reed>0)
zone=np.select([protect,rim&(wet>=.23),(far>0)&(den>.53)&(wet>.14),wet>=.31,(sl>=6)&(sl<23)&(den>.25)&~rim],[0,1,2,3,4],default=0)
ratio=[0,.10,.115,.12,.07]
lift=np.array([1,1.05,1.05,1.075,1])
def objs():
 for ob in s.objects:
  if ob.type!='MESH' or not ob.modifiers or ob.modifiers[0].type!='NODES' or not ob.data.attributes.get('Scale'):continue
  src=next(n for n in ob.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
  a=np.empty((len(ob.data.vertices),3),'f');ob.data.vertices.foreach_get('co',a.ravel())
  sc=np.empty_like(a);ob.data.attributes['Scale'].data.foreach_get('vector',sc.ravel())
  i=((a[:,0]+32)*5).astype(int)+320*((a[:,1]+12)*5).astype(int)
  yield ob,src,a,sc,i

rng=np.random.default_rng(44502)
grid=defaultdict(list);tot=np.zeros(5,int);tally=Counter()
baseline={}
for ob,src,a,sc,i in objs():
 baseline[ob.name]=np.column_stack((a,sc))
 tot+=np.bincount(zone[i],minlength=5)
 for (xx,yy,_),ix in zip(a.tolist(),i.tolist()):grid[ix].append((xx,yy))
 if not src.name.startswith('Cattail'):
  sc[:,2]*=lift[zone[i]]
  ob.data.attributes['Scale'].data.foreach_set('vector',sc.ravel())
  ob.data.update()
np.savez(P/'baseline.npz',**baseline)
print('base',tot,flush=True)
template=next(o for o in s.objects if o.name.startswith('Scatter ')).modifiers[0].node_group
models=[o for o in seed.objects if o.name.startswith('Seed | ') and 'tiny' not in o.name]
arr={o:np.array([v.co[:] for v in o.data.vertices]) for o in models}
groups=defaultdict(list)
for k in (1,2,3,4):
 target=round(tot[k]*ratio[k])
 if not target:continue
 cells=np.flatnonzero(zone==k)
 weight=(.5+den[cells])*(1+.23*np.sin(u[cells]*2+w[cells])+.15*np.cos(w[cells]*2.5))
 for i in rng.choice(cells,size=int(target)*(45 if k==1 else 9),replace=True,p=weight/weight.sum()):
  if tally[k]>=target:break
  x1,y1=pts[i,:2]+rng.uniform(-.09,.09,2)
  if any((x1-a)**2+(y1-bb)**2<.064**2 for off in (-321,-320,-319,-1,0,1,319,320,321) for a,bb in grid.get(i+off,())):continue
  pt,n,*_=tree.ray_cast((x1,y1,16),(0,0,-1))
  if pt.z<.07 or n.z<.8661 or blocked(x1,y1,pt.z-.02):continue
  opts=[o for o in models if ('Ridge' not in o.name if k!=4 else 'Fresh' not in o.name)]
  if k==1:opts=[o for o in opts if "small" in o.name]
  src=opts[rng.integers(len(opts))]
  rot=Vector((0,0,1)).rotation_difference(n)@Quaternion((0,0,1),rng.random()*math.tau)
  sc=rng.uniform(.83,1.17)*(.9+.22*wet[i])*(.79 if k==1 else 1)
  scale=(sc,sc,sc*lift[k])
  xyz=(arr[src]*scale)@np.array(rot.to_matrix()).T
  rad=np.hypot(*xyz[:,:2].T).max()+.018
  def ok():
   for ring in range(1,math.ceil(rad/.055)+1):
    dist=rad*ring/math.ceil(rad/.055)
    for j in range(7*ring):
     angle=j*math.tau/(7*ring);xx=x1+dist*cos(angle);yy=y1+dist*sin(angle)
     if not (-32<xx<32 and -12<yy<85.8):return False
     idx=int((yy+12)*5)*320+int((xx+32)*5)
     if den[idx]<=0:return False
     g=tree.ray_cast((xx,yy,16),(0,0,-1))[0]
     if not g or g.z<.02 or blocked(xx,yy,g.z-.01):return False
   return True
  if not ok():continue
  pt.z-=.009
  grid[i].append((x1,y1))
  groups[src].append((tuple(pt),tuple(rot.to_euler()),scale))
  tally[k]+=1
print('new',tally,flush=True)
col=b.data.collections.new('06 | Meadow finish • Poly Haven');s.collection.children.link(col)
for src,rows in groups.items():
 data=np.array(rows,'f')
 mesh=b.data.meshes.new('Finish '+src.name);mesh.from_pydata(data[:,0].tolist(),[],[])
 for idx,key in enumerate(['Rotation','Scale']):
  layer=mesh.attributes.new(key,'FLOAT_VECTOR','POINT');layer.data.foreach_set('vector',np.ascontiguousarray(data[:,idx+1]).ravel())
 mesh.update()
 ob=b.data.objects.new('Finish '+src.name,mesh);col.objects.link(ob)
 ng=template.copy();next(n for n in ng.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value=src
 ob.modifiers.new('Grass | instances','NODES').node_group=ng
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_GrassFinishV4.blend'))
