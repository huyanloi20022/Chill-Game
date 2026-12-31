import bpy as b, pathlib,json
D=pathlib.Path(__file__).parent
b.ops.wm.open_mainfile(filepath=str(D.parents[1]/'Models/PolyHaven/grass_medium_02/grass_medium_02_4k.blend'),load_ui=False,use_scripts=False)
def uvfaces(m,ref=False):
 uv=m.uv_layers.active.data
 for p in m.polygons:
  if ref or p.material_index<4:
   yield tuple(tuple(uv[l].uv) for l in p.loop_indices)
bank=set(f for c in 'abcde' for f in uvfaces(b.data.objects['grass_medium_02_'+c].data,True))
data={}
for n in ('TallGrass','Sedge','Cattail'):
 for version in ('V3','V4'):
  b.ops.wm.open_mainfile(filepath=str(D.parent/version/(n+'.blend')),load_ui=False,use_scripts=False)
  total=matches=roots=loose=0
  for o in b.data.objects:
   if not o.asset_data:continue
   m=o.data
   for f in uvfaces(m):total+=1;matches+=f in bank
   adj={}
   for p in m.polygons:
    if p.material_index>=4:continue
    a,*vs=p.vertices
    for v in vs:
     adj.setdefault(a,set()).add(v);adj.setdefault(v,set()).add(a)
   while adj:
    seen=set();q=[next(iter(adj))]
    for v in q:
     if v in seen:continue
     seen.add(v);q.extend(adj.pop(v))
    roots+=1
    if min(m.vertices[j].co.z for j in seen)>0:loose+=1
  data[n+'_'+version]=dict(faces=total,matching_uv=matches,percent=round(100*matches/total,2),leaf_components=roots,above_ground=loose)
print(data,flush=True)
(D/'audit.json').write_text(json.dumps(data,indent=2))
