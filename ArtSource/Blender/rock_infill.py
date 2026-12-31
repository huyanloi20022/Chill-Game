from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'roots_layout_v4.py').read_text(encoding='utf-8-sig').split('def reserve')[0].replace('WetlandLayoutV4','RockMeadow'))
m=land.data
c=np.empty((len(den)*4,4),'f');m.attributes['Grass_Plan'].data.foreach_get('color',c.ravel())
gray=(c[::4,:3].round(2)==np.array([.09,.11,.10],dtype='f')).all(1)
pts=np.empty((len(den),3),'f');m.polygons.foreach_get('center',pts.ravel())
seed=b.data.collections['Grass | source meshes (hidden)']

rng=np.random.default_rng(781)
from mathutils import Euler
groups=defaultdict(list)
pool=[[o for o in seed.objects if o.name.startswith(tag) and 'dead' not in o.name and 'tiny' not in o.name] for tag in ('grass_bermuda','grass_medium_02','grass_medium_01')]
pool[2]=[o for o in seed.objects if o.name.startswith('Seed | ') and o.name.endswith('Fresh') and 'tiny' not in o.name]
print([len(g) for g in pool],flush=True)
shape={}
for src in sum(pool,[]):
 arr=np.array([v.co[:] for v in src.data.vertices])
 shape[src]=arr
colors=c.reshape(-1,4,4)
ref=[colors[np.where(np.isclose(c[::4,0],val,atol=.006))[0][0]].copy() for val in [.56,.18,.02]]
ids=[]
counts=Counter()
def zone(u,w):
 if u<0 and 27<w<41:return 'west'
 if u>6 and 6<w<49:return 'east'
 return 'other'
def good(u,w,h):
 return h>.045 and not blocked(u,w,h-.01)
for i in np.flatnonzero(gray):
 u,w,_=map(float,pts[i])
 p,n,*_=tree.ray_cast((u,w,16),(0,0,-1))
 if not good(u,w,p.z) or n.z<.57:continue
 humid=.78*wet[i]+.22*math.exp(-max(0,p.z)/2)
 patch=.5+.20*sin(u*1.9+sin(w*1.33))+.17*cos(w*2.3-u*.7)+.13*sin(u*4.5+w*3.2)
 val=min(.98,(.61+.67*humid)*min(1,(n.z-.57)/.31)**1.1*(.36+1.06*patch))
 if val<.075:continue
 used=0
 for j in range(int(val*4.85+rng.random())):
  a,t=rng.uniform(-.079,.079,2)
  x1,y1=u+a,w+t
  pt,norm,*_=tree.ray_cast((x1,y1,16),(0,0,-1))
  if norm.z<.57 or not good(x1,y1,pt.z):continue
  typ=0 if rng.random()<.29-.15*val else (1 if rng.random()<.14 else 2)
  src=pool[typ][rng.integers(len(pool[typ]))]
  scale=rng.uniform(.82,1.24)*(.74+.55*val)*(1.38 if typ==0 else 1)
  rot=Vector((0,0,1)).rotation_difference(norm)@Quaternion((0,0,1),rng.random()*math.tau)
  xyz=shape[src]@np.array(rot.to_matrix()).T*scale
  rad=np.hypot(*xyz[:,:2].T).max()+.018
  safe=True
  for j2 in range(1,math.ceil(rad/.055)+1):
   dist=rad*j2/math.ceil(rad/.055)
   for k in range(7*j2):
    angle=k*math.tau/(7*j2)
    xx=x1+cos(angle)*dist;yy=y1+sin(angle)*dist
    q=tree.ray_cast((xx,yy,16),(0,0,-1))[0]
    if q is None or not good(xx,yy,q.z) or (xx>0 and yy>46 and not gray[int((yy+12)*5)*320+int((xx+32)*5)]):
     safe=False;break
   if not safe:break
  if not safe:continue
  pt.z-=.009+.008*(1-norm.z)
  groups[src].append((tuple(pt),tuple(rot.to_euler()),(scale,)*3))
  counts[zone(u,w)]+=1;counts[('Bermuda','Medium02','Medium01')[typ]]+=1
  used+=1
 if used:
  ids.append(i);den[i]=val;exc[i]=0
  colors[i]=ref[int(val>.36)+int(val>.69)]
print('NEW',counts,len(ids),flush=True)
assert counts['west']>0 and counts['east']>0
np.save(P/'filled.npy',ids)
for key,ar in [('Grass_Density',den),('Grass_Exclusion',exc)]:m.attributes[key].data.foreach_set('value',ar)
m.attributes['Grass_Plan'].data.foreach_set('color',c.ravel())
m.update()
col=b.data.collections.new('05 | Rock meadow • Poly Haven');s.collection.children.link(col)
template=next(o for o in s.objects if o.name.startswith('Scatter ')).modifiers[0].node_group
for src,rows in groups.items():
 data=np.array(rows,'f')
 mesh=b.data.meshes.new('Infill '+src.name);mesh.from_pydata(data[:,0].tolist(),[],[])
 for idx,key in enumerate(['Rotation','Scale']):
  layer=mesh.attributes.new(key,'FLOAT_VECTOR','POINT');layer.data.foreach_set('vector',np.ascontiguousarray(data[:,idx+1]).ravel())
 mesh.update()
 ob=b.data.objects.new('Infill '+src.name,mesh);col.objects.link(ob)
 ng=template.copy();next(n for n in ng.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value=src
 ob.modifiers.new('Grass | instances','NODES').node_group=ng
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_RockStage.blend'))
