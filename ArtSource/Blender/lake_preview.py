import bpy,numpy as np,math
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
bpy.ops.mesh.primitive_cube_add(size=2,location=(-3.5,46.5,-2.6))
lake=bpy.context.object
lake.name='Lake | Preview Z 0'
lake.scale=(22.5,34.5,2.6)
bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
for p in lake.data.vertices:
 if p.co.z<0:
  p.co.x*=.78
  p.co.y*=.82
lake.data.update()
exec((root/'Blender/waterline.py').read_text())
m=bpy.data.materials.new('Lake | Fresnel and absorption')
lake.data.materials.append(m)
m.diffuse_color=(.05,.27,.34,1)
m.use_nodes=True
tree=m.node_tree
tree.nodes.clear()
def node(kind,x,y,**params):
 n=tree.nodes.new('ShaderNode'+kind)
 n.location=(x,y)
 for key,value in params.items():n.inputs[key].default_value=value
 return n
def link(a,k,b,l):tree.links.new(a.outputs[k],b.inputs[l])
out=node('OutputMaterial',680,100)
bs=node('BsdfPrincipled',320,150,**{'Base Color':(.061,.275,.32,1),'Roughness':.14,'IOR':1.333,'Transmission Weight':.65})
vol=node('VolumeAbsorption',310,-390,Color=(.09,.63,.76,1),Density=.62)
link(bs,0,out,'Surface')
link(vol,0,out,'Volume')
coord=node('TexCoord',-920,0)
scale=node('VectorMath',-710,0)
scale.operation='MULTIPLY'
scale.inputs[1].default_value=(1,3.2,1)
link(coord,'Object',scale,0)
noise=node('TexNoise',-455,0,Scale=2.4,Detail=2.5,Roughness=.48)
link(scale,0,noise,'Vector')
bump=node('Bump',-90,0,Strength=.38,Distance=.048)
link(noise,'Fac',bump,'Height')
link(bump,'Normal',bs,'Normal')
bpy.data.libraries.write(str(root/'Blender/Lake_water.blend'),{lake})
import bpy,numpy as np,math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
o=next(o for o in s.objects if o.type=='MESH' and o!=lake)
v=np.empty((157290,3),'f')
o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
before=np.load(root/'Blender/lake_depth.npy')
print('Shore change',np.max(abs(v[abs(before[:,2])<.1,2]-before[abs(before[:,2])<.1,2])))
for data in [before,v]:
 z=data[:,2].reshape(490,321)
 slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
 print('Profile',z.min(),z.max(),np.percentile(slope,[90,99,100]))
s.cycles.samples=14
s.render.resolution_percentage=100
def render(name,w,h):
 s.render.resolution_x=w
 s.render.resolution_y=h
 s.render.filepath=str(root/'Previews'/name)
 bpy.ops.render.render(write_still=True)
render('Water_Master.png',800,450)
s.cycles.samples=2
cam=s.camera
cam.data.type='ORTHO'
cam.data.ortho_scale=119
s.world.color=(.19,.21,.24)
s.objects['Sun'].rotation_euler=(1.12,.55,-.7)
w,h=400,300
canvas=np.zeros((h*4,w*2,4),'f')
for i in range(8):
 ang=i*math.pi/4
 target=Vector((0,36,0))
 cam.location=target+Vector((90*math.sin(ang),-90*math.cos(ang),80))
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
out.save_render(str(root/'Previews/Water_360.png'),scene=s)


