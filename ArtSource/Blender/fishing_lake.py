from mathutils.noise import noise
import bpy as b, math, random
from math import sin, cos, exp, atan, pi
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
rng=random.Random(45)
def group(name):
 c=b.data.collections.new(name)
 s.collection.children.link(c)
 return c
def mat(name,col):
 m=b.data.materials.new(name)
 m.diffuse_color=(*col,1)
 return m
soil=mat('Bare earth',(.84,.84,.84))
def obj(name,data):
 o=b.data.objects.new(name,data)
 c.objects.link(o)
 return o
def mesh(name,v,f,m):
 d=b.data.meshes.new(name)
 d.from_pydata(v,[],f)
 d.update()
 d.materials.append(m)
 return obj(name,d)
c=group('01   Shore and lake bed')
def mix(t,keys):
 for (a,u),(d,v) in zip(keys,keys[1:]):
  if t<=d:return u+(v-u)*max(0,(t-a)/(d-a))
 return keys[-1][1]
def height(x,y):
 a=.49*noise((x*.38,y*.38,2))+.12*noise((x*1.1,y*1.1,5))
 l=mix(y,[(0,-11),(20,-12),(26,-16),(30,-18),(31,-11),(32,-8),(34,-3),(36,2.7),(39,-1),(42,2),(49,-6),(68,-12),(90,-20)])
 r=mix(y,[(0,10),(16,8),(20,8.9),(24,11.6),(28,11),(32,15),(38,16),(44,21),(54,16),(70,15),(90,20)])
 front=16.04+.35*cos(x*1.15)+.27*sin(x*2.3)+.9*exp(-((x-2.7)/1.2)**2)-1.25*exp(-((x-5.5)/1.55)**2)
 shore=min(.245,(front-y)*.46)+a*.035
 sides=max(l-x,x-r)+a
 fade=mix(y,[(0,1),(30,1),(39,.42),(56,.21),(77,.05)])
 ridge=max(sides,-2-y+.6*sin(x*.7))
 hill=min(4.5+1.5*noise((x*.095,y*.095,3))+a, ridge*(.63+.54*exp(-((y-30)/5)**2) if x<0 else .64))
 if hill<0:hill*=.48
 if hill>0:hill=(hill+a*min(1,hill))*fade
 bottom=max(-3.2+a*.3,shore,min(.36,(y-76)*.3))
 return max(bottom,hill)+max(0,1.2-abs(bottom-hill))**2/4.8
nx,ny=321,490
v=[((i-160)*.2,j*.2-12) for j in range(ny) for i in range(nx)]
land=mesh('Shore | editable 20 cm grid',[(x,y,height(x,y)) for x,y in v],[(k,k+1,k+nx+1,k+nx) for k in range(nx*(ny-1)) if k%nx!=nx-1],soil)
for p in land.data.polygons:p.use_smooth=True
c=group('02   Cameras')
def cam(name,pos,target,lens):
 o=obj(name,b.data.cameras.new(name))
 o.location=pos
 o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 o.data.lens=lens
 return o
s.camera=cam('Master | reference overlay', (0,0,3.65),(0,550,3.65-29),24.75)
cam('TPS | west',(-2,13.6,2.42),(-2,25,.8),28)
cam('TPS | east',(5.8,12,2.42),(3,26,.8),28)
ref=s.camera.data.background_images.new()
ref.image=b.data.images.load(str(root/'Concepts/HappyGame_Style_Master.png'))
ref.image.pack()
ref.alpha=.45
ref.display_depth='FRONT'
s.camera.data.show_background_images=False
sun=obj('Sun',b.data.lights.new('Sun','SUN'))
sun.data.energy=3
sun.rotation_euler=(.75,.6,-.3)
s.world=b.data.worlds.new('Sky')
s.world.color=(.55,.69,.83)
s.render.engine='CYCLES'
s.cycles.samples=3
s.cycles.use_denoising=True
s.render.resolution_x=1600
s.render.resolution_y=900
s.render.resolution_percentage=100
s.render.filepath='//../Previews/FishingLake_White.png'
for area in b.context.screen.areas:
 if area.type=='VIEW_3D':
  sp=area.spaces.active
  sp.region_3d.view_perspective='CAMERA'
  sp.overlay.show_overlays=False
  sp.shading.color_type='MATERIAL'
  sp.shading.show_cavity=True
b.context.view_layer.objects.active=land
land.select_set(True)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/HappyGame_FishingLake.blend'))
s.render.resolution_percentage=50
b.ops.render.render(write_still=True)



