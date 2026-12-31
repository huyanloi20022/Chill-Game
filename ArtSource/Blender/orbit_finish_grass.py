from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'panorama_natural_v4.py').read_text(encoding='utf-8-sig').replace('NaturalLightV4','GrassFinish'))
cam.data.lens=35
for name,eye,target in [('West',(-13,31,ground(-13,31)+5.3),(-16,35,ground(-16,35))),('East',(15,29,ground(15,29)+3.3),(20,31,ground(20,31))),('Far',(-13,63,ground(-13,63)+2.3),(-12,68,ground(-12,68)))]:
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/(name+'.png'))
 b.ops.render.render(write_still=True)
