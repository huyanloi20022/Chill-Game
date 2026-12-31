from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'panorama_natural_v4.py').read_text(encoding='utf-8-sig').split('for deg')[0].replace('NaturalLightV4','RockMeadow'))
s.render.resolution_x=720;s.render.resolution_y=405
s.cycles.samples=9
cam.data.lens=36
for name,eye,target in [('WestBank',(-16,24,12),(-16,34,2)),('EastBank',(6,25,13),(19,29,2)),('Sand',(8,52,13),(20,54,1)),('WestDetail',(-13,31,ground(-13,31)+5.3),(-16,35,ground(-16,35))),('EastDetail',(15,29,ground(15,29)+3.3),(20,31,ground(20,31)))]:
 cam.location=eye
 cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/(name+'.png'))
 b.ops.render.render(write_still=True)
