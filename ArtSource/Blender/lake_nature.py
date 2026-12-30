"""Blender source library for the two lake shores. Z up, metric."""
import bpy, bmesh, random
from pathlib import Path
from mathutils import Vector as V, noise
from math import sin,cos,tau
D=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.context.scene.unit_settings.system='METRIC'
random.seed(42)
u=random.uniform
mats=[]
for name,col in [('Bark','453d30'),('Shade','233e20'),('Moss','46652b'),('Sunlit','89a845'),('Tips','b4bb59'),('Cliff','58594f'),('Berry','873e49')]:
 m=bpy.data.materials.new(name);m.diffuse_color=tuple((int(col[i:i+2],16)/255)**2.2 for i in [0,2,4])+(1,);m.roughness=.93;mats.append(m)
verts=[];faces=[];indices=[]
def poly(points,idx):
 n=len(verts);verts.extend(points);faces.append(tuple(range(n,n+len(points))));indices.append(idx)
def flush(name,x,y):
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(verts,[],faces);mesh.update()
 for m in mats:mesh.materials.append(m)
 mesh.polygons.foreach_set('material_index',indices)
 o=bpy.data.objects.new(name,mesh);bpy.context.collection.objects.link(o);o.location=(x,y,0)
 verts.clear();faces.clear();indices.clear()
def branch(a,b,r,s):
 axis=(b-a).normalized();x=axis.orthogonal().normalized();y=axis.cross(x)
 ring=[x*cos(i*tau/7)+y*sin(i*tau/7) for i in range(7)]
 for i,v in enumerate(ring):
  w=ring[i-1];poly([a+w*r,a+v*r,b+v*s,b+w*s],0)
def foliage(c,r,n,red=False):
 for i in range(n):
  t=u(0,tau);q=u(-1,1);d=(1-q*q)**.5*u(.25,1)
  p=c+r*V((cos(t)*d,sin(t)*d,q*.75))
  f=u(0,tau);h=V((cos(f),sin(f),u(-.8,.9)))*u(.047,.132)*min(1,r*1.86)
  w=V((-sin(f),cos(f),u(-1,1)))*h.length*u(.23,.47)
  tone=max(1,min(4,int(2.55+q*1.44+u(-.7,.7))))
  poly([p-h,p+w,p+h,p-w],6 if red and q>.67 else tone)
for variant in range(2):
 p=V((0,0,-.18))
 for i in range(12):
  a=p.copy();p=a+V((u(-.18,.18)+.055*(variant*2-1),u(-.15,.15),.64))
  branch(a,p,.17*(1-i/13),.17*(1-(i+1)/13))
  if i<3:continue
  for j in range(2):
   t=i*2.38+j*3.14+variant
   b=p+V((cos(t),sin(t),u(.45,1.05)))*u(.8,1.74)*(1-.055*(i-4))
   branch(p,b,.061,.018)
   for k in [-1,0,1]:
    tip=b+V((cos(t+k),sin(t+k),u(.4,1.3)))*u(.44,.93)
    branch(b,tip,.024,.006)
    foliage(tip,u(.54,.92),159)
 flush('Alder'+str(variant),variant*6,0)
for j in range(2):
 for i in range(12):
  t=i*2.4;p=V((cos(t)*u(.05,.56),sin(t)*u(.05,.56),u(.16,.6)))
  branch(V((0,0,0)),p,.013,.003);foliage(p,.29,64,j==1)
 flush('Brush'+str(j),j*2,-4)
for i in range(84):
 t=u(0,tau);a=V((u(-.29,.29),u(-.29,.29),-.06));w=V((-sin(t),cos(t),0))*u(.006,.021);h=u(.22,.82)
 b=a+V((cos(t)*.09,sin(t)*.09,h*.64));c=a+V((cos(t)*u(.13,.4),sin(t)*u(.13,.4),h))
 poly([a-w,a+w,b+w*.57,b-w*.57],2);poly([b-w*.57,b+w*.57,c],random.choice([2,3,4]))
flush('Sedge',4,-4)
for j in range(4):
 bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=4,radius=.5)
 for v in bm.verts:
  x,y,z=v.co;v.co=V((x,y,z+.22*x))
  for k in range(3):v.co[k]=max(-.394,min(.407,v.co[k]))
  v.co*=1+.25*noise.fractal(v.co*3+V((j,0,2)),.9,2.1,4)
  v.co.z+=.17*x-.07*y
 bm.normal_update()
 for face in bm.faces:poly([v.co.copy() for v in face.verts],5)
 bm.free();flush('Schist'+str(j),j*1.6,-6)
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(D/'LakeNature.blend'))
bpy.ops.export_scene.gltf(filepath=str(D.parent/'Exports'/'LakeNature.glb'),export_format='GLB',export_yup=True)
