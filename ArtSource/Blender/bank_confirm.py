import bpy as b
for group in (b.data.objects,b.data.meshes,b.data.collections,b.data.materials,b.data.node_groups):
 print([o.name for o in group if o.name.startswith(('Marsh |','Rush ','Cattail ','Sedge ','Wetland |','02 | Marsh'))][:25])
for m in b.data.materials:
 if m.name in ('Grass | Fresh','Sedge | Fresh','Cattail | Shade'):
  print(m.name,next(n for n in m.node_tree.nodes if n.type=='GROUP').inputs['Value'].default_value)
