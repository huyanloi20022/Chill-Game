import bpy as b
from pathlib import Path
D=Path(__file__).resolve().parent
count=0
for m in b.data.materials:
 tag,_,state=m.name.partition(" | ")
 if tag=='Grass' and state in ('Fresh','Meadow','Ridge'):
  values=dict(Value=1.48,Saturation=.96,Hue=.506,Translucency=.48)
 elif tag in ('TallGrass','Sedge','Cattail') and state in ('Fresh','Sun','Shade','Dry'):
  values=dict(Value={'Fresh':1.22,'Sun':1.28,'Shade':.98,'Dry':.66}[state],Saturation=1.19 if state!='Dry' else .92,Translucency=.46)
 else:continue
 g=next(n for n in m.node_tree.nodes if n.type=='GROUP')
 if tag!='Grass':values['Hue']=g.inputs['Hue'].default_value+(.021 if state!='Dry' else .009)
 print(m.name,values,flush=True)
 for field,vv in values.items():g.inputs[field].default_value=vv
 count+=1
assert count==15,count
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(D/'FishingLake_PaletteV4.blend'))
from pathlib import Path
D=Path(__file__).resolve().parent
P=D.parent/'Previews'/'WetlandLayoutV4'
code=(D/'audit_wetlands.py').read_text(encoding='utf-8-sig')
import bpy as b,numpy as np
from mathutils import Vector
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith("Shore"))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):return z[round(y*5+60),round(x*5+160)]
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
s.cycles.samples=12;s.cycles.use_denoising=True
s.render.resolution_percentage=100
s.render.resolution_x=960;s.render.resolution_y=540
s.render.filepath=str(P/'Master.png')
b.ops.render.render(write_still=True)
s.render.resolution_x=640;s.render.resolution_y=360
exec(code[code.index('for ex,ey'):code.index("exec((D/'audit_banks")].replace("Wetlands_",""))
