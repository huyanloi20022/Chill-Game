import bpy as b,numpy as np,math,os
from mathutils import Vector
from pathlib import Path
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith('Shore'))
v=np.empty((157290,3),'f')
land.evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
z=v[:,2].reshape(490,321)
def ground(x,y):
 u=x*5+160;w=y*5+60
 i=np.floor(u).astype(int);j=np.floor(w).astype(int)
 a=u-i;c=w-j
 return (1-c)*((1-a)*z[j,i]+a*z[j,i+1])+c*((1-a)*z[j+1,i]+a*z[j+1,i+1])
rocks=[o for o in s.objects if o.name.startswith('rock_')]

root=Path(__file__).resolve().parents[1]
X,Y,H=v.T
def G(x,y,w,h):return np.exp(-.5*(((X-x)/w)**2+((Y-y)/h)**2))
def smooth(x):
 x=np.clip(x,0,1)
 return x*x*(3-2*x)
orig=H.copy()
H+=smooth((H-.2)/1.6)*(.67*G(-16.4,33.8,4.9,1.65)+.4*G(-21,33.5,3,1.5)+.41*G(-9.8,33.5,2.2,1.4)+.44*G(14,20,1.6,3)+.65*G(17.3,28,1.7,4.5)+.37*G(20,36,1.3,5))
for _ in range(12):
 pad=np.pad(z,1,mode='edge')
 mean=(pad[2:,1:-1]+pad[:-2,1:-1]+pad[1:-1,2:]+pad[1:-1,:-2])*.25
 z+=smooth((z-.15)/.75)*G(-15,33,9,3).reshape(z.shape)*(mean-z)
k=land.shape_key_add(name='Earth over rock shoulders',from_mix=True)
k.relative_key=land.data.shape_keys.key_blocks['Rear relief and softened cliff toes']
k.data.foreach_set('co',v.ravel());k.value=1
land.data.shape_keys.update_tag()
def vertices(o):
 p=np.empty((len(o.data.vertices),3),'f')
 o.data.vertices.foreach_get('co',p.ravel())
 M=np.array(o.matrix_world)
 return p@M[:3,:3].T+M[:3,3]
for o in rocks:
 p=vertices(o)
 x,y,h=p.T
 if o.name.startswith('rock_face'):
  o.data=o.data.copy()
  left=x.mean()<0
  f=smooth((h-h.max()*.48)/(.49*h.max()))
  if left:
   y+=f*(.36+.16*np.sin(x*1.7))
   cap=4.04+.23*np.sin(x*1.05)+.09*np.cos(x*2.4)-.24*np.maximum(x+11,0)
   h-=.5*((h-cap)+np.sqrt((h-cap)**2+.16))*f
   h-=f*.05
   if o.name=='rock_face_01.002':h+=.36
  else:
   x+=.48*f
   h-=f*(.24+.12*np.sin(y*1.6))
  M=np.array(o.matrix_world.inverted())
  o.data.vertices.foreach_set('co',(p@M[:3,:3].T+M[:3,3]).astype('f').ravel())
  o.data.update()
  d=h-ground(x,y)
  moss=np.maximum(smooth((.58-d)/.63),f*.82)
  o.data.attributes.new('Moss fringe','FLOAT','POINT').data.foreach_set('value',moss.astype('f'))
 else:
  d=h-ground(x,y)
  if -8<x.mean()<-2 and 39<y.mean()<48 and d.max()>.12:
   o.location.z-=(d.max()-.09)*.73
  if d.max()<.018:
   o.location.z+=min(.045-d.max(),-d.min()-.015)
# Mossy shelves and dark earth at the intersections, driven by local height above the bank
for name in ['rock_face_01','rock_face_02','rock_moss_set_01']:
 t=b.data.materials[name].node_tree
 def N(kind,x,y):
  n=t.nodes.new('ShaderNode'+kind);n.location=(x,y);return n
 def L(a,i,c,j):t.links.new(a.outputs[i],c.inputs[j])
 def op(mode,a,bval,x,y):
  n=N('Math',x,y);n.operation=mode
  t.links.new(a,n.inputs[0])
  if isinstance(bval,float):n.inputs[1].default_value=bval
  else:t.links.new(bval,n.inputs[1])
  return n.outputs[0]
 geo=N('NewGeometry',-1600,-980)
 sep=N('SeparateXYZ',-1400,-980);L(geo,'Normal',sep,0)
 noise=N('TexNoise',-1370,-1240);L(geo,0,noise,0)
 noise.inputs['Scale'].default_value=3.4;noise.inputs['Detail'].default_value=5
 rough=op('MULTIPLY',noise.outputs[0],1.9,-1100,-1250)
 facing=op('MULTIPLY',sep.outputs[2],.6,-1100,-980)
 fac=op('ADD',rough,facing,-890,-1130)
 if name!='rock_moss_set_01':
  attr=N('Attribute',-1360,-1650);attr.attribute_name='Moss fringe'
  fac=op('ADD',fac,op('MULTIPLY',attr.outputs['Fac'],.72,-1100,-1650),-680,-1250)
 mask=N('MapRange',-450,-1300)
 mask.interpolation_type='SMOOTHERSTEP'
 mask.inputs[1].default_value=1.36 if name!='rock_moss_set_01' else 1.23
 mask.inputs[2].default_value=2.17 if name!='rock_moss_set_01' else 1.85
 mask.inputs[4].default_value=.74 if name!='rock_moss_set_01' else .46
 t.links.new(fac,mask.inputs[0])
 tex=N('TexImage',-660,-1800)
 tex.image=next(im for im in b.data.images if 'leafy_grass_diff' in im.name)
 tex.projection='BOX';tex.projection_blend=.4
 scale=N('VectorMath',-880,-1800);scale.operation='SCALE';scale.inputs['Scale'].default_value=.58
 L(geo,0,scale,0);L(scale,0,tex,0)
 color=N('MixRGB',-270,-1710);color.blend_type='MULTIPLY';color.inputs[0].default_value=1
 color.inputs[2].default_value=(.29,.57,.17,1);L(tex,0,color,1)
 bs=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
 pin=bs.inputs['Base Color']
 mix=N('MixRGB',20,-1050);t.links.new(pin.links[0].from_socket,mix.inputs[1])
 L(mask,0,mix,0);L(color,0,mix,2);t.links.new(mix.outputs[0],pin)
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_seams.blend'))
exec((root/'Blender/audit_exact.py').read_text())
s.render.use_persistent_data=True
s.render.resolution_percentage=50
s.cycles.samples=5
for cam,name in [('Master | reference overlay','Master'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('Seams_'+name+'.png'))
 b.ops.render.render(write_still=True)
exec((root/'Blender/audit_banks.py').read_text().replace('Audit_banks','Seams_360'))

