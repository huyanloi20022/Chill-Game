from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'roots_layout_v4.py').read_text(encoding='utf-8-sig').split('def reserve')[0].replace('WetlandLayoutV4','RockMeadow'))
m=land.data
c=np.empty((len(den)*4,4),'f');m.attributes['Grass_Plan'].data.foreach_get('color',c.ravel())
gray=(c[::4,:3].round(2)==np.array([.09,.11,.10],dtype='f')).all(1)
pts=np.empty((len(den),3),'f');m.polygons.foreach_get('center',pts.ravel())
seed=b.data.collections['Grass | source meshes (hidden)']

P=D.parent/'Previews'/'GrassFinal'
h=z[:-1,:-1]*.5+z[1:,1:]*.5
h=h.ravel()
sl=((slope[:-1,:-1]+slope[1:,1:])*.5).ravel()
allrows=[];counts=Counter()
for ob in s.objects:
 if ob.type!='MESH' or not ob.modifiers or ob.modifiers[0].type!='NODES' or not ob.data.attributes.get('Scale'):continue
 info=next((n for n in ob.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO'),None)
 if not info:continue
 src=info.inputs['Object'].default_value
 if not src:continue
 label=ob.users_collection[0].name
 counts[label]+=len(ob.data.vertices)
 key=2 if label.startswith('V4') else 1 if label.startswith('05 |') else 0
 a=np.empty((len(ob.data.vertices),3),'f');ob.data.vertices.foreach_get('co',a.ravel())
 sc=np.empty_like(a);ob.data.attributes['Scale'].data.foreach_get('vector',sc.ravel())
 i=((a[:,0]+32)*5).astype(int)+320*((a[:,1]+12)*5).astype(int)
 tall=max(v.co.z for v in src.data.vertices)*sc[:,2]
 allrows.append(np.column_stack((i,tall,np.full(len(i),key),a)))
print(counts,flush=True)
rows=np.vstack(allrows)
ix=rows[:,0].astype(int)
print('total',len(ix),'exc',sum(exc[ix]>0),'dry',sum(wet[ix]<.1),'slope',np.percentile(sl[ix],[50,95,100]))
report=[]
for name,reg in [('base',(den>0)),('infill',np.isin(np.arange(len(den)),np.load(D.parent/'Previews'/'RockMeadow'/'filled.npy')))]:
 for f,ar,br in [('wet',wet,[0,.25,.6,1.01]),('height',h,[-10,2,5,25]),('slope',sl,[0,15,30,90])]:
  for l,r in zip(br,br[1:]):
   mask=reg&(ar>=l)&(ar<r)
   sel=mask[ix]
   if not sum(sel):continue
   report.append([name,f,l,r,int(mask.sum()),int(sel.sum()),round(sel.sum()/(mask.sum()*.04),2),round(100*np.mean(rows[sel,1]),1),round(np.mean(rows[sel,1]>.35)*100,1)])
print(report,flush=True)
(P/'stats.json').write_text(json.dumps([dict(counts),report]))
np.save(P/'rows.npy',rows)
risk=Counter()
for i,ht,k,u,w,hh in rows:
 u=float(u);w=float(w)
 g=tree.ray_cast((u,w,16),(0,0,-1))[0].z
 if blocked(u,w,g-.002):risk['rock'+str(k)]+=1
 if hh-g>.001:risk['air'+str(k)]+=1
 if g<0:risk['low'+str(k)]+=1
print('risk',risk,flush=True)
