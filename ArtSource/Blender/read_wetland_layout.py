import bpy as b,numpy as np
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'WetlandLayoutV4';P.mkdir(exist_ok=True)
data={}
for t in ['Rush','Sedge','Cattail']:
 rows=[]
 for o in sorted([o for o in b.context.scene.objects if o.name.startswith('Marsh | '+t)],key=lambda o:o.name):
  src=next(n for n in o.modifiers[0].node_group.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
  pts=np.empty((len(o.data.vertices),3),'f');rot=np.empty_like(pts);sc=np.empty_like(pts)
  o.data.vertices.foreach_get('co',pts.ravel())
  for k,q in [('Rotation',rot),('Scale',sc)]:o.data.attributes[k].data.foreach_get('vector',q.ravel())
  print(t,src.name,len(pts),np.round(src.dimensions[:],3),round(max(v.co.z for v in src.data.vertices),3),flush=True)
  rows.append(np.column_stack((pts,rot,sc,np.full(len(pts),int(src.name[-2:])),np.full(len(pts),max(v.co.z for v in src.data.vertices)))))
 data[t]=np.concatenate(rows)
 print(t,len(data[t]),np.percentile(data[t][:,3:9],[1,50,99],axis=0).round(3).tolist(),flush=True)
np.savez_compressed(P/'layout.npz',**data)
