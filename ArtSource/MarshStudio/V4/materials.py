from pathlib import Path
import bpy as b,json
D=Path(__file__).parent
report={}
for name in ('TallGrass','Sedge','Cattail'):
 for version in ('V3','V4'):
  b.ops.wm.open_mainfile(filepath=str(D.parent/version/(name+'.blend')),load_ui=False,use_scripts=False)
  total=dry=top=0
  for o in b.data.objects:
   if o.asset_data and o.name.endswith('LOD0'):
    for p in o.data.polygons:
     if p.material_index<4:total+=p.area
     if p.material_index==3:
      dry+=p.area
      top=max(top,max(o.data.vertices[i].co.z for i in p.vertices))
  report[name+version]=dict(dry_material_area_percent=round(dry/total*100,2),dry_max_height_m=round(top,3))
print(report)
(D/'materials.json').write_text(json.dumps(report,indent=2))
