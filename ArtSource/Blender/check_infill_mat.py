import bpy as b
for o in b.data.collections['Grass | source meshes (hidden)'].objects:
 if o.name.startswith(('grass_medium_01','Seed | large','grass_bermuda_01_geometry_small_f')):print(o.name,[m.name if m else '-' for m in o.data.materials])
