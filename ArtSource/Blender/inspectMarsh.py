import bpy as b,numpy as np
s=b.context.scene
for key in ['Rush','Sedge','Cattail','medium_02_e_geo']:
 obs=[o for o in s.objects if key in o.name and o.modifiers]
 o=obs[0];print('OBJ',o.name,o.location[:],[(a.name,a.data_type) for a in o.data.attributes]);p=np.array([v.co[:] for ob in obs for v in ob.data.vertices]);print(len(p),np.percentile(p,[0,50,100],axis=0).round(3).tolist())
 if key=='Rush':
  for n in o.modifiers[0].node_group.nodes:print(n.type,[(i.name,str(i.default_value)) for i in n.inputs if hasattr(i,'default_value') and not i.is_linked][:3])
land=next(o for o in s.objects if o.name.startswith('Shore')); print('terrain',land.location[:],[(a.name,a.data_type) for a in land.data.attributes], [g.name for g in land.vertex_groups])
