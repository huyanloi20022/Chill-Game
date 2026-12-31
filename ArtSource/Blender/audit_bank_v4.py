from pathlib import Path
D=Path(__file__).resolve().parent
code=(D/'audit_hidden.py').read_text(encoding='utf-8-sig')
code=code.replace("P=D.parent/'Previews'","P=D.parent/'Previews'/'BankFinalV4'").replace('replace("Path(__file__).parent.parent","D.parent")','replace("Path(__file__).parent.parent/\'Previews\'","P")')
code=code.replace("s.cycles.samples=6","s.cycles.samples=8")
extra="""
cam=s.camera
cam.data.lens=32
s.render.resolution_x=960
s.render.resolution_y=540
for eye,tar,name in [((-1.2,11.8,1.62),(1.9,16.4,.7),'Pier'),((.2,21.5,1.6),(-1.3,15.2,.48),'Return'),((-11,23,1.38),(-16.5,19.8,.52),'Near')]:
 cam.location=eye
 cam.rotation_euler=(Vector(tar)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/(name+'.png'))
 b.ops.render.render(write_still=True)
"""
code=code.replace("exec((D/'audit_banks.py')",extra+"\nexec((D/'audit_banks.py')")
exec(code)
