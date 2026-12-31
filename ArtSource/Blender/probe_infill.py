from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'roots_layout_v4.py').read_text(encoding='utf-8-sig').split('def reserve')[0].replace('WetlandLayoutV4','RockMeadow'))
m=land.data
c=np.empty((len(den)*4,4),'f');m.attributes['Grass_Plan'].data.foreach_get('color',c.ravel())
gray=(c[::4,:3].round(2)==np.array([.09,.11,.10],dtype='f')).all(1)
pts=np.empty((len(den),3),'f');m.polygons.foreach_get('center',pts.ravel())
seed=b.data.collections['Grass | source meshes (hidden)']
print('wet',np.percentile(wet[gray],[0,25,50,75,100]),'all',np.percentile(wet,[0,25,50,75,100]))
for ob in list(seed.objects)[::4]:print(ob.name,tuple(round(q,2) for q in ob.dimensions),min(p.co.z for p in ob.data.vertices))
for o in s.objects:
 if o.name.startswith('Scatter '):
  print(o.name,[n.type for n in o.modifiers[0].node_group.nodes]);break
np.savez(P/'plan.npz',pts=pts,gray=gray,c=c[::4],wet=wet)
