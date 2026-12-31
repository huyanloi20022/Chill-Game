import bpy as b
assert [o.name for o in b.context.scene.objects if o.type=='LIGHT']==['Sun']
assert not any(l.name.startswith(('Reeds fill','Reeds rim')) for l in b.data.lights)
print('Sun only',b.data.lights['Sun'].energy,flush=True)
from pathlib import Path
D=Path(__file__).resolve().parent
code=(D/'audit_hidden.py').read_text(encoding='utf8-sig' if False else 'utf-8-sig')
code=code.replace("P=D.parent/'Previews'","P=D.parent/'Previews'/'NaturalLightV4'").replace('replace("Path(__file__).parent.parent","D.parent")','replace("Path(__file__).parent.parent/\'Previews\'","P")')
code=code.replace("s.cycles.samples=6","s.cycles.samples=8")
exec(code)
