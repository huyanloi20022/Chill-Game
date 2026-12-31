from pathlib import Path
D=Path(__file__).resolve().parent
code=(D/'audit_hidden.py').read_text(encoding='utf-8-sig')
code=code.replace("P=D.parent/'Previews'","P=D.parent/'Previews'/'ForegroundV4'").replace('replace("Path(__file__).parent.parent","D.parent")','replace("Path(__file__).parent.parent/\'Previews\'","P")')
code=code.replace("s.cycles.samples=6","s.cycles.samples=8")
extra="""
cam=s.camera
cam.data.lens=32
s.render.resolution_x=960
s.render.resolution_y=540
for eye,tar,name in [((-2.65,1.7,3.45),(1.7,3.2,2.8),'Close'),((.5,8.1,2.15),(.5,2.3,2.9),'Return'),((-11,23,1.38),(-16.5,19.8,.52),'Near')]:
 cam.location=eye
 cam.rotation_euler=(Vector(tar)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/(name+'.png'))
 b.ops.render.render(write_still=True)
"""
code=code.replace("exec((D/'audit_banks.py')",extra+"\nexec((D/'audit_banks.py')")
code=code.replace("960 if key=='Master'","1360 if key=='Master'").replace("540 if key=='Master'","764 if key=='Master'").replace("s.cycles.samples=8","s.cycles.samples=12")
exec(code)
