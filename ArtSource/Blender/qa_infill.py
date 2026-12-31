from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'roots_layout_v4.py').read_text(encoding='utf-8-sig').split('def reserve')[0].replace('WetlandLayoutV4','RockMeadow'))
m=land.data
c=np.empty((len(den)*4,4),'f');m.attributes['Grass_Plan'].data.foreach_get('color',c.ravel())
gray=(c[::4,:3].round(2)==np.array([.09,.11,.10],dtype='f')).all(1)
pts=np.empty((len(den),3),'f');m.polygons.foreach_get('center',pts.ravel())
seed=b.data.collections['Grass | source meshes (hidden)']
from mathutils import Euler
f=np.load(P/'plan.npz')
changed=np.any(abs(f['c']-c[::4])>.001,axis=1)
print('changed',changed.sum(),'outside',sum(changed&~f['gray']),flush=True)
assert not (changed&~f['gray']).any()
counts=Counter()
for ob in b.data.collections['05 | Rock meadow • Poly Haven'].objects:
 src=next(n for n in ob.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
 assert src in seed.objects.values()
 raw=np.array([v.co[:] for v in src.data.vertices])
 for j,vv in enumerate(ob.data.vertices):
  u,w,h=vv.co
  i=int((w+12)*5)*320+int((u+32)*5)
  assert f['gray'][i] and changed[i] and den[i]>0 and not exc[i]
  g=tree.ray_cast((u,w,16),(0,0,-1))[0].z
  assert h<g and not blocked(u,w,h)
  counts['centers']+=1
  rot=Euler(ob.data.attributes['Rotation'].data[j].vector).to_matrix()
  scale=ob.data.attributes['Scale'].data[j].vector.x
  proj=raw@np.array(rot).T*scale
  for dx,dy,dz in np.unique(np.round(proj[raw[:,2]<.018],3),axis=0):
   x1,y1=u+dx,w+dy
   z1=tree.ray_cast((x1,y1,16),(0,0,-1))[0].z
   counts['baseSamples']+=1
   if blocked(x1,y1,z1-.002):counts['rock']+=1
print(counts,flush=True)
(P/'check.json').write_text(json.dumps(counts))
