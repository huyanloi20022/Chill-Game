import bpy as b, pathlib
from mathutils import Vector as V
D=pathlib.Path(__file__).parent
for i,n in enumerate(['grass_medium_01_large_a_LOD0','grass_medium_02_e','grass_bermuda_01_seedling_d','TallGrass','Sedge','Cattail']):
 if i<3:continue
 key=n[:15] if i<3 else n
 if i<3:
  key='_'.join(n.split('_')[:3])
  path=D.parent/'Models/PolyHaven'/key/(key+'_4k.blend')
 else:path=D/(n+'.blend')
 b.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
 obj=b.data.objects[n if i<3 else n+'_Mature_LOD0']
 assets=[x for x in b.data.objects if x.asset_data]
 assert len(assets)==15 and all(im.packed_file for im in b.data.images if im.source=='FILE')
 assert all(not x.data.validate() and all(p.area>0 for p in x.data.polygons) for x in assets)
 print('PASS',n,flush=True)
 s=b.data.scenes.new('Test')
 b.context.window.scene=s
 o=obj.copy();s.collection.objects.link(o);o.parent=None;o.location=(0,0,0);o.hide_render=False;o.hide_viewport=False
 b.context.view_layer.update()
 vs=[o.matrix_world@p.co for p in o.data.vertices]
 lo,hi=[V([f(v[j] for v in vs) for j in range(3)]) for f in (min,max)]
 mid=(lo+hi)*.5
 print(n,hi-lo,[(im.name,im.size[:]) for im in b.data.images if im.source=='FILE'][:6],flush=True)
 s.world=b.data.worlds.new('Neutral');s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.75,.75,.75,1);s.view_settings.exposure=1.25
 for vec,p in [((3,-4,5),2.8),((-2,3,2),2)]:
  l=b.data.lights.new('Sun','SUN');l.energy=p;l.angle=.25
  a=b.data.objects.new('Sun',l);s.collection.objects.link(a);a.rotation_euler=(-V(vec)).to_track_quat('-Z','Y').to_euler()
 cam=b.data.objects.new('Camera',b.data.cameras.new('Camera'));s.collection.objects.link(cam);s.camera=cam;cam.data.type='ORTHO'
 s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.transparent_max_bounces=28;s.cycles.use_denoising=True
 s.render.resolution_percentage=100;s.render.resolution_x=s.render.resolution_y=640;s.view_settings.look='AgX - Medium High Contrast'
 try:
  prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='CUDA';prefs.refresh_devices()
  for dev in prefs.devices:dev.use=dev.type=='CUDA'
  if any(d.use for d in prefs.devices):s.cycles.device='GPU'
 except:pass
 from math import sin,cos,pi
 s.render.resolution_x=360;s.render.resolution_y=418;s.cycles.samples=5;s.view_settings.exposure=.54
 mid=V((0,0,mid.z))
 cam.data.ortho_scale=max(max((v.x**2+v.y**2)**.5*2.1,abs(v.z-mid.z)*2.15) for v in vs)
 for j in range(8):
  d=V((sin(j*pi/4),-cos(j*pi/4),.17))
  cam.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler()
  cam.location=mid+d*5
  s.render.filepath=str(D/f'angle{i}{j}.png')
  b.ops.render.render(write_still=True)
