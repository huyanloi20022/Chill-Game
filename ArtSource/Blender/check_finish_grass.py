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

old=np.load(P/'baseline.npz');counter=Counter();flags=Counter()
for ob,src,a,sc,i in objs():
 new=ob.name.startswith('Finish ')
 if new:
  assert (zone[i]>0).all() and src in seed.objects.values()
  counter['new']+=len(i)
 else:
  prev=old[ob.name]
  assert np.array_equal(prev[:,:3],a) and np.array_equal(prev[:,3:5],sc[:,:2])
  mask=zone[i]==0
  assert np.array_equal(prev[mask,5],sc[mask,2])
  if src.name.startswith('Cattail'):assert np.array_equal(prev[:,5],sc[:,2])
  else:assert np.allclose(prev[:,5]*lift[zone[i]],sc[:,2])
  counter['lift']+=int(np.sum(prev[:,5]!=sc[:,2]))
 counter['total']+=len(i)
 raw=np.array([v.co[:] for v in src.data.vertices]) if new else None
 for j,(x1,y1,h) in enumerate(a.tolist()):
  g=tree.ray_cast((x1,y1,16),(0,0,-1))[0].z
  if blocked(x1,y1,g-.002):flags['rock']+=1
  if h-g>.001:flags['air']+=1
  if g<0:flags['underwater']+=1
  if exc[i[j]]:flags['excluded']+=1
  if new:
   rot=np.array(Euler(ob.data.attributes['Rotation'].data[j].vector).to_matrix())
   for dx,dy,dz in np.unique(np.round((raw[raw[:,2]<.015]*sc[j])@rot.T,3),axis=0):
    xx=x1+dx;yy=y1+dy
    z1=tree.ray_cast((xx,yy,16),(0,0,-1))[0].z
    counter['bases']+=1
    if blocked(xx,yy,z1-.002):flags['rootRock']+=1
print(counter,flags,flush=True)
(P/'test.json').write_text(json.dumps([counter,flags]))
