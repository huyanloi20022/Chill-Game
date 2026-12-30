import bpy as b,numpy as np,math,random
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=b.context.scene
assets=[]
for name in ['rock_face_01','rock_face_02','rock_moss_set_01']:
 path=root/'Models/PolyHaven'/name/(name+'_4k.blend')
 with b.data.libraries.load(str(path)) as (src,dst):
  dst.objects=src.objects
 for o in dst.objects:
  if o.type!='MESH':continue
  assets.append(o)
  print(o.name,len(o.data.vertices),tuple(round(x,2) for x in o.dimensions),tuple(round(x,2) for x in o.rotation_euler),o.parent,[m.type for m in o.modifiers],o.active_material.name)
  print('normal',sum((p.normal*p.area for p in o.data.polygons),Vector()).normalized())
rng=random.Random(138)
def group(name):
 c=b.data.collections.new(name)
 s.collection.children.link(c)
 return c
west=group('04   West cliff')
east=group('05   East ledges')
rim=group('06   Moss and shoreline')
land=next(o for o in s.objects if o.name.startswith('Shore'))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):return float(z[round(5*y+60),round(5*x+160)])
for a in assets:
 for n in a.active_material.node_tree.nodes:
  if n.type=='TEX_IMAGE':
   assert Path(b.path.abspath(n.image.filepath)).exists(),n.image.filepath
   n.image.filepath=b.path.relpath(n.image.filepath)
for i in [0,1,2]:
 t=assets[i].active_material.node_tree
 bs=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
 pin=bs.inputs['Base Color']
 src=pin.links[0].from_socket
 m=t.nodes.new('ShaderNodeMixRGB')
 m.location=bs.location-Vector((235,0))
 m.blend_type='MULTIPLY'
 m.inputs[0].default_value=1
 m.inputs[2].default_value=[(.58,.66,.55,1),(.38,.51,.46,1),(.81,.99,.62,1)][i]
 t.links.new(src,m.inputs[1]);t.links.new(m.outputs[0],pin)
def put(i,c,x,y,w,d,h,angle,top,rx=0,ry=0):
 a=assets[i]
 o=a.copy()
 c.objects.link(o)
 o.rotation_euler=tuple(math.radians(k) for k in (rx,ry,angle))
 bounds=np.array(a.bound_box)
 o.scale=Vector((w,d,h))
 o.scale=tuple(np.array(o.scale)/np.ptp(bounds,axis=0))
 mat=o.rotation_euler.to_matrix()@__import__('mathutils').Matrix.Diagonal(o.scale)
 center=mat@Vector(bounds.mean(axis=0))
 high=max((mat@p.co).z for p in a.data.vertices)
 o.location=(x-center.x,y-center.y,top-high)
 return o
for spec in [(-22,31,8.8,6,5.4,18,4.63),(-16.6,31.6,9.7,6.7,5.9,-6,4.96),(-11.7,32,7.4,5.7,5.2,17,4.45)]:
 put(1,west,*spec,-6,[-5,-6,7,5][len(west.objects)])
for spec in [(-8.4,33.5,6.3,5.3,3.8,17,3.07),(-5.6,35,5.5,4.5,2.9,7,1.93),(11.8,20,5,4.4,3.4,-64,2.54),(15.7,25,7.1,6.1,4.7,-54,3.79),(15.1,30.3,6.2,5.6,3.8,-93,2.88),(19,33.7,8.5,6,4.9,-74,4.4),(18.6,42,5.3,4.8,3.3,-85,2.37)]:
 put(0,west if spec[0]<0 else east,*spec,-6,[6,-6,-6,8,5,-5,6][len(west.objects)+len(east.objects)-3])
def cluster(x,y,w,ang,count):
 for j in range(count):
  u=0 if not j else rng.uniform(-1.16,1.16)*w
  f=0 if not j else rng.uniform(-.48,.48)*w
  a=math.radians(ang)
  X=x+u*math.cos(a)-f*math.sin(a)
  Y=y+u*math.sin(a)+f*math.cos(a)
  size=w if not j else w*rng.uniform(.14,.58)
  h=size*rng.uniform(.42,.71)
  put(rng.randrange(2,8),rim,X,Y,size,size*rng.uniform(.61,.97),h,ang+rng.uniform(-48,48),ground(X,Y)+h*rng.uniform(.48,.79),rng.uniform(-13,13),rng.uniform(-15,15))
for spec in [(-19,29.4,3.6,5,9),(-15.7,29.6,3.4,-9,7),(-11.1,30.1,4.2,14,11),(-8,31.4,2.35,19,6),(-4,33,1.5,8,6),(-.7,34.2,2.6,12,9),(1.4,35,1.7,18,8),(3.3,36.7,.79,68,5),(8.65,18.4,1.6,54,8),(10,20.8,2.6,50,8),(12.8,25,2.95,60,8),(13.4,29,3.2,103,8),(13.4,31.7,2.5,84,7),(16,36,1.25,70,6),(-8.4,16.4,.94,7,10),(-6.6,16.3,.51,9,6),(7.45,16.5,.63,30,5)]:
 cluster(*spec)
for spec in [(-8.8,32.5,3.1,17,8),(-6.3,32.7,2.1,18,7),(-3.2,33.8,2,12,8),(2.6,35.6,1.13,15,7),(12,23.8,2.65,64,7),(15,32,2.3,50,7),(8.3,17.2,1.5,56,7),(14.8,28,2.7,80,6),(-17.7,30.3,4.7,10,7),(-13.6,30,4.1,-14,6)]:
 cluster(*spec)
# Blend the cut edges of the two scanned walls into the existing banks
X,Y=v[:,:2].T
Z=v[:,2]
b.context.view_layer.update()
def smooth(A,r):
 w=np.exp(-.5*(np.arange(-3*r,3*r+1)/r)**2)
 for axis in (0,1):
  A=np.apply_along_axis(lambda row:np.convolve(np.pad(row,3*r,mode='edge'),w/w.sum(),'valid'),axis,A)
 return A
for col in [west,east]:
 support=np.full_like(z,-8)
 for piece in col.objects:
  coords=np.empty((len(piece.data.vertices),3),'f')
  piece.data.vertices.foreach_get('co',coords.ravel())
  M=np.array(piece.matrix_world)
  P=coords@M[:3,:3].T+M[:3,3]
  for off in np.arange(1.15,5,.2):
   xx=P[:,0]+(off if col==east else 0)
   yy=P[:,1]+(off if col==west else 0)
   np.maximum.at(support,(np.rint(yy*5+60).astype(int),np.rint(xx*5+160).astype(int)),P[:,2]-.28-.16*(off-1.4)**2)
 for _ in range(4):
  support=np.maximum.reduce([support,np.roll(support,1,0)-.19,np.roll(support,-1,0)-.19,np.roll(support,1,1)-.19,np.roll(support,-1,1)-.19])
 z[:]+=np.maximum(0,smooth(np.maximum(support,z),3)-z)*np.clip((z+.25)/.95,0,1)*np.clip((support-z+1.5)/1.5,0,1)
k=land.shape_key_add(name='Cliff backing',from_mix=True)
k.relative_key=land.data.shape_keys.key_blocks[4]
k.data.foreach_set('co',v.ravel())
k.value=1
land.data.shape_keys.update_tag()
b.context.view_layer.update()
for spec in [(-8.3,33.7,2.8,18,6),(-6.4,34.4,1.65,25,5),(-5.4,34.6,1.25,4,4),(-17.9,31.5,2.6,37,4),(13.1,21.4,2.15,70,6),(15.8,29,2.4,70,6),(17.9,33.4,2.5,88,6),(18.9,39.4,1.8,85,6)]:
 cluster(*spec)
b.context.view_layer.update()
for rock in list(west.objects)+list(east.objects)+list(rim.objects):
 coords=np.empty((len(rock.data.vertices),3),'f')
 rock.data.vertices.foreach_get('co',coords.ravel())
 M=np.array(rock.matrix_world)
 P=coords@M[:3,:3].T+M[:3,3]
 gap=np.min(P[:,2]-z[np.rint(P[:,1]*5+60).astype(int),np.rint(P[:,0]*5+160).astype(int)])
 if gap>-.04:rock.location.z-=gap+.04
print('Counts',len(west.objects),len(east.objects),len(rim.objects))
s.render.use_simplify=True
s.cycles.texture_limit='1024'
s.cycles.texture_limit_render='1024'
s.render.simplify_subdivision_render=2
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_rocks.blend'))
s.render.resolution_percentage=50
s.cycles.samples=4
s.render.use_persistent_data=True
for cam,name in [('Master | reference overlay','Master'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('Rocks_'+name+'.png'))
 b.ops.render.render(write_still=True)






s.camera=s.objects['Master | reference overlay']
import bpy,numpy as np,math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
s.render.use_persistent_data=True
s.cycles.samples=3
s.render.resolution_percentage=100
def render(name,w,h):
 s.render.resolution_x=w
 s.render.resolution_y=h
 s.render.filepath=str(root/'Previews'/name)
 bpy.ops.render.render(write_still=True)

cam=s.camera
cam.data.type='ORTHO'
cam.data.ortho_scale=58
s.world.color=(.19,.21,.24)
s.objects['Sun'].rotation_euler=(1.12,.55,-.7)
w,h=520,340
canvas=np.zeros((h*4,w*2,4),'f')
for i in range(8):
 ang=i*math.pi/4
 target=Vector((0,27,1))
 cam.location=target+Vector((55*math.sin(ang),-55*math.cos(ang),37))
 cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 render('Orbit_preview.png',w,h)
 im=bpy.data.images.load(s.render.filepath)
 u=(3-i//2)*h
 t=i%2*w
 canvas[u:u+h,t:t+w]=np.array(im.pixels[:]).reshape(h,w,4)
 bpy.data.images.remove(im)
out=bpy.data.images.new('Orbit',w*2,h*4,float_buffer=True)
out.pixels.foreach_set(canvas.ravel())
s.view_settings.view_transform='Standard'
out.save_render(str(root/'Previews/Rocks_360.png'),scene=s)


