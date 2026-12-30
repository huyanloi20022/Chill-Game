import bpy as b,numpy as np,math,random
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=b.context.scene
rng=random.Random(138)
def group(name):
 c=b.data.collections.new(name)
 s.collection.children.link(c)
 return c
land=next(o for o in s.objects if o.name.startswith('Shore'))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):return float(z[round(5*y+60),round(5*x+160)])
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

assets=[next(o for o in s.objects if o.name.startswith(n+'.')) for n in ['rock_face_01','rock_face_02']+['rock_moss_set_01_rock%02d'%i for i in range(1,7)]]
near=group('07   Near bank and gravel')
rear=group('08   Back ridge')
far=group('09   Distant shore')
sides=group('10   Broken ledges')
rng.seed(933)
R=rng.uniform
X,Y,Z=v.T
mask=np.zeros_like(X)
def footprint(x,y,w,d):
 ids=(abs(X-x)<w*1.9)&(abs(Y-y)<d*1.9)
 mask[ids]=np.maximum(mask[ids],np.exp(-((X[ids]-x)/w)**2-((Y[ids]-y)/d)**2))
for o in list(s.objects):
 if o.name.startswith('rock_'):
  p=o.matrix_world@Vector(np.mean(o.bound_box,axis=0))
  footprint(p.x,p.y,max(.25,o.dimensions.x*.78),max(.25,o.dimensions.y*.78))
def outcrop(c,x,y,w,ang,count,low=.53):
 a=math.radians(ang)
 for j in range(count):
  u=R(-1.12,1.12)*w if j else 0
  f=R(-.46,.46)*w if j else 0
  xx=x+u*math.cos(a)-f*math.sin(a)
  yy=y+u*math.sin(a)+f*math.cos(a)
  size=w*(1 if not j else R(.15,.63))
  if abs(xx)<7.4+size*.56 and 6<yy<23 and c!=near:continue
  if abs(xx)>30 or yy< -10.8:continue
  base=ground(xx,yy)
  if base<-.55*size:continue
  height=size*low*R(.66,1.18)
  put(rng.randrange(2,8),c,xx,yy,size,size*R(.55,.98),height,ang+R(-31,31),base+height*R(.43,.74),R(-12,12),R(-18,18))
  footprint(xx,yy,.22+size*.82,.2+size*.66)
# banks visible when turning away from water
for x,y,w,a in [(-21,21,4,58),(-18,17,3,34),(-15,14,2.6,49),(-12,11,3.7,62),(-10,8,2.1,50),(-15,6,4.2,55),(-10,2,3.3,10),(-6,-1,2.6,18),(-3,-5,4.6,-18),(2,-3,2.4,15),(7,-2,4.1,28),(10,1,3.4,64),(13,4,3,34),(10,7,2.4,76),(13,10,4,55),(10,13,2.7,65),(9,15.8,2,42)]:
 outcrop(rear,x,y,w,a,9)
for x,y,w,a in [(-23,27,3.8,56),(-19,31,2.3,2),(-15,31.4,3.6,6),(-9.9,32.2,3.5,-13),(-6,33,2.9,19),(-4,35,2.3,6),(-2,37,3,15),(1.1,35.6,1.8,16),(2.8,36.4,1.2,26),(-8,37,3.5,20),(11,16,2.9,62),(11,19,2.3,55),(14,22,3.1,49),(16,25,3.5,68),(14.6,27,2.5,42),(17,30.5,3.8,72),(14.2,32.3,2.2,67),(16.9,34,2.4,66),(18,37,2.8,105),(20,36,3,88),(19,41,2.6,55)]:
 outcrop(sides,x,y,w,a,8)
# Broken stretches of rock with quiet intervals at the back of the lake
for y in [39,41,46,48,51,57,59,63,69,72,75]:
 row=z[60+y*5]
 ids=np.where(row<0)[0]
 for side,i in [(-1,ids[0]),(1,ids[-1])]:
  if rng.random()<.2:continue
  outcrop(far,i/5-32+side*R(.1,1.25),y,R(1.2,3.2),R(60,110),7,.44)
for x,y in [(-8,74),(-6,76),(3,77),(9,74),(12,72),(-6,43),(21,46),(-12,57),(16,62)]:
 outcrop(far,x,y,R(1.6,3.5),R(-20,30),6,.4)
for x,y,w in [(-12,16,1.6),(-10,16.6,1.35),(-8,16.7,1.1),(-6.7,16.5,.72),(-5.6,16.2,.24),(-2.2,15.65,.26),(1.1,15.97,.38),(2.7,16.2,.48),(6.8,15.5,.39),(7.9,16.3,1.1),(8.6,17,1.35),(-6.4,12.7,.49),(6.7,12.1,.4)]:
 outcrop(near,x,y,w,8,10,.4)
b.context.view_layer.update()
for c in (near,far,rear,sides):
 print(c.name,len(c.objects))
 for o in c.objects:
  p=np.empty((len(o.data.vertices),3),'f')
  o.data.vertices.foreach_get('co',p.ravel())
  mat=np.array(o.matrix_world)
  p=p@mat[:3,:3].T+mat[:3,3]
  gaps=p[:,2]-z[np.rint(p[:,1]*5+60).astype(int).clip(0,489),np.rint(p[:,0]*5+160).astype(int).clip(0,320)]
  o.location.z-=max(0,np.percentile(gaps,12)+.012)
# paint mixed earth under the grouped stones
attr=land.data.attributes.new('Rock margins','FLOAT','POINT')
attr.data.foreach_set('value',mask)
t=land.active_material.node_tree
def N(kind,x,y):
 n=t.nodes.new('ShaderNode'+kind);n.location=x,y
 return n
def mathnode(mode,a,bval,x,y):
 n=N('Math',x,y);n.operation=mode
 t.links.new(a,n.inputs[0])
 if isinstance(bval,float):n.inputs[1].default_value=bval
 else:t.links.new(bval,n.inputs[1])
 return n.outputs[0]
at=N('Attribute',260,1470);at.attribute_name=attr.name
geo=N('NewGeometry',280,1120)
noise=N('TexNoise',490,1140)
noise.inputs['Scale'].default_value=2.2
noise.inputs['Detail'].default_value=5
t.links.new(geo.outputs[0],noise.inputs[0])
fac=mathnode('MULTIPLY',at.outputs['Fac'],mathnode('MULTIPLY',noise.outputs[0],1.75,740,1320),940,1450)
blend=next(n for n in t.nodes if n.label=='Meadow')
grass=blend.inputs[0].links[0].from_socket
blend.location=(1750,100)
inv=N('Math',1140,1080);inv.operation='SUBTRACT';inv.inputs[0].default_value=1
t.links.new(fac,inv.inputs[1]);inv.use_clamp=True
t.links.new(mathnode('MULTIPLY',grass,inv.outputs[0],1390,1000),blend.inputs[0])
mud=next(n for n in t.nodes if n.label=='mud_forest' and n.type=='BSDF_PRINCIPLED')
soil=N('MixShader',2050,200)
t.links.new(mathnode('MULTIPLY',fac,.75,1680,820),soil.inputs[0])
t.links.new(blend.outputs[0],soil.inputs[1]);t.links.new(mud.outputs[0],soil.inputs[2])
out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL')
out.location=(2350,200)
t.links.new(soil.outputs[0],out.inputs[0])
for name in ['rock_moss_set_01','rock_face_01','rock_face_02']:
 tree=b.data.materials[name].node_tree
 bs=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
 pin=bs.inputs['Base Color']
 source=pin.links[0].from_socket
 geo=tree.nodes.new('ShaderNodeNewGeometry')
 sep=tree.nodes.new('ShaderNodeSeparateXYZ')
 tree.links.new(geo.outputs[0],sep.inputs[0])
 wet=tree.nodes.new('ShaderNodeMapRange')
 wet.inputs[1].default_value=-.04;wet.inputs[2].default_value=.34
 wet.inputs[3].default_value=.6;wet.inputs[4].default_value=1
 tree.links.new(sep.outputs[2],wet.inputs[0])
 tint=tree.nodes.new('ShaderNodeMixRGB');tint.blend_type='MULTIPLY';tint.inputs[0].default_value=1
 tree.links.new(source,tint.inputs[1]);tree.links.new(wet.outputs[0],tint.inputs[2]);tree.links.new(tint.outputs[0],pin)
 for j,n in enumerate([geo,sep,wet,tint]):n.location=bs.location+Vector((-900+220*j,500))
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_full.blend'))
s.render.use_persistent_data=True
s.render.resolution_percentage=50
s.cycles.samples=4
for cam,name in [('Master | reference overlay','Master'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('Banks_'+name+'.png'))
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
cam.data.ortho_scale=100
s.world.color=(.19,.21,.24)
s.objects['Sun'].rotation_euler=(1.12,.55,-.7)
w,h=520,380
canvas=np.zeros((h*4,w*2,4),'f')
for i in range(8):
 ang=i*math.pi/4
 target=Vector((0,33,1))
 cam.location=target+Vector((55*math.sin(ang),-55*math.cos(ang),54))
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
out.save_render(str(root/'Previews/Banks_360.png'),scene=s)


