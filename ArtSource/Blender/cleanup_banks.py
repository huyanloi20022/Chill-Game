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
X,Y,Z=v.T
def g(x,y,w,h):return np.exp(-.5*(((X-x)/w)**2+((Y-y)/h)**2))
Z+=(.63*g(-6,1,3,2.4)-.38*g(6,2,2.4,3)+.47*g(12,8,2,3)+.29*g(-10,9,2,2))*np.clip((13-Y)/4,0,1)
# Ease only the most abrupt parts of the cliff support.
for _ in range(14):
 p=np.pad(z,1,mode='edge')
 avg=(p[2:,1:-1]+p[:-2,1:-1]+p[1:-1,2:]+p[1:-1,:-2])*.25
 z+=.78*(avg-z)*np.clip((z-.08)/.42,0,1)*np.clip((Y.reshape(z.shape)-24)/3,0,1)
k=land.shape_key_add(name='Rear relief and softened cliff toes',from_mix=True)
k.relative_key=land.data.shape_keys.key_blocks['Cliff backing']
k.data.foreach_set('co',v.ravel());k.value=1
land.data.shape_keys.update_tag()
b.context.view_layer.update()
lod={}
rng=np.random.default_rng(94)
for o in rocks:
 if o.name.startswith('rock_face_02'):
  i=int(o.name[-3:])
  o.rotation_euler.z+=math.radians([0,7,-4,8][i])
  o.scale.z*=[1,.96,1.025,.91][i]
 if not o.name.startswith('rock_moss'):continue
 x,y,_=o.location
 if y<8:
  o.location.x+=rng.uniform(-1.05,1.05)
  o.location.y+=rng.uniform(-1.6,1.6)
  o.scale.z*=rng.uniform(.75,1.17)
 if x>10 and 18<y<33 and max(o.dimensions)<1.7 and rng.random()<.38:
  o.location.x+=rng.uniform(1,3.8)
  o.location.y+=rng.uniform(-1,1)
 size=max(o.dimensions)
 ratio=.055 if size<.58 else .16 if size<1.7 or y>45 else .48
 key=(o.data.name,ratio)
 if key not in lod:
  mod=o.modifiers.new('Reduce shared mesh','DECIMATE')
  mod.ratio=ratio
  dg=b.context.evaluated_depsgraph_get()
  mesh=b.data.meshes.new_from_object(o.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
  o.modifiers.remove(mod)
  mesh.name='Moss '+key[0]+' '+str(ratio)
  lod[key]=mesh
 o.data=lod[key]
b.context.view_layer.update()
mask=np.zeros(len(v),'f')
for o in rocks:
 pts=np.empty((len(o.data.vertices),3),'f')
 o.data.vertices.foreach_get('co',pts.ravel())
 M=np.array(o.matrix_world)
 x,y,h=(pts@M[:3,:3].T+M[:3,3]).T
 d=h-ground(x,y)
 lift=0
 if o.name.startswith('rock_moss'):
  if o.location.y<8 or (o.location.x>10 and 18<o.location.y<33):
   lift=-np.percentile(d,53)
  lift=np.clip(lift,-d.max()+min(.04,np.ptp(d)*.28),-d.min()-.008)
  if np.any((abs(x)<6.5)&(y>9)&(y<15)):
   lift=min(lift,.065-d.max())
  o.location.z+=lift
 cx,cy=x.mean(),y.mean()
 w=.14+.75*np.ptp(x);r=.13+.72*np.ptp(y)
 ids=(abs(X-cx)<2*w)&(abs(Y-cy)<2*r)
 mask[ids]=np.maximum(mask[ids],np.exp(-((X[ids]-cx)/w)**2-((Y[ids]-cy)/r)**2))
land.data.attributes['Rock margins'].data.foreach_set('value',mask)
t=land.active_material.node_tree
grass=next(n for n in t.nodes if n.label=='Patchy grass line')
grass.inputs[1].default_value=.58
grass.inputs[2].default_value=.91
wet=next(n for n in t.nodes if n.label=='Mud to sand')
wet.inputs[2].default_value=.32
# Use a second scale of the existing sand layer to break the flat beach outline.
node=t.nodes.new('ShaderNodeTexNoise');node.location=(-450,1960)
node.inputs['Scale'].default_value=.52;node.inputs['Detail'].default_value=5
t.links.new(next(n for n in t.nodes if n.type=='NEW_GEOMETRY').outputs[0],node.inputs[0])
n=t.nodes.new('ShaderNodeMapRange');n.location=(-200,1960)
n.inputs[1].default_value=.28;n.inputs[2].default_value=.72
n.inputs[3].default_value=-.17;n.inputs[4].default_value=.17
t.links.new(node.outputs[0],n.inputs[0])
add=t.nodes.new('ShaderNodeMath');add.location=(0,1700);add.operation='ADD'
t.links.new(grass.inputs[0].links[0].from_socket,add.inputs[0])
t.links.new(n.outputs[0],add.inputs[1]);t.links.new(add.outputs[0],grass.inputs[0])
b.context.view_layer.update()
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_checked.blend'))
s.render.use_persistent_data=True
s.render.resolution_percentage=50
s.cycles.samples=5
for cam,name in [('Master | reference overlay','Master'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('Checked_'+name+'.png'))
 b.ops.render.render(write_still=True)
exec((root/'Blender/audit_banks.py').read_text().replace('Audit_banks','Checked_360'))
