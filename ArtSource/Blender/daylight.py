import bpy as b
from mathutils import Vector
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=b.context.scene
def node(kind,x,y,**kw):
 n=t.nodes.new('ShaderNode'+kind)
 n.location=x,y
 for k,v in kw.items():n.inputs[k].default_value=v
 return n
def link(a,i,c,j):t.links.new(a.outputs[i],c.inputs[j])
def ramp(a,i,x,y,colors):
 r=node('ValToRGB',x,y)
 cr=r.color_ramp
 cr.elements.remove(cr.elements[1])
 for j,(p,col) in enumerate(colors):
  e=cr.elements.new(p) if j else cr.elements[0]
  e.position=p
  e.color=(*col,1)
 link(a,i,r,0)
 return r
def mathop(op,a,i,val,x,y):
 n=node('Math',x,y)
 n.operation=op
 link(a,i,n,0)
 n.inputs[1].default_value=val
 return n
t=s.world.node_tree
t.nodes.clear()
coord=node('TexCoord',-850,0)
sep=node('SeparateXYZ',-620,0)
link(coord,'Normal',sep,0)
sky=ramp(sep,2,-400,50,[(0,(.70,1.11,1.36)),(.11,(.28,.66,.97)),(.7,(.12,.37,.65))])
bg=node('Background',-80,0,Strength=.67)
link(sky,0,bg,0)
link(bg,0,node('OutputWorld',180,0),0)
sun=s.objects['Sun']
sun.rotation_euler=Vector((.75,-1,-.47)).to_track_quat('-Z','Y').to_euler()
sun.data.energy=4
sun.data.color=(1,.84,.61)
sun.data.angle=.15
t=s.objects['Lake | Preview Z 0'].active_material.node_tree
n=t.nodes['Noise Texture']
n.noise_dimensions='4D'
n.inputs['W'].driver_add('default_value').driver.expression='frame / 165.0'
n.inputs['Scale'].default_value=1.65
t.nodes['Bump'].inputs['Distance'].default_value=.075
t.nodes['Bump'].inputs['Strength'].default_value=.53
bs=t.nodes['Principled BSDF']
bs.inputs['Base Color'].default_value=(.09,.31,.37,1)
bs.inputs['Transmission Weight'].default_value=.52
bs.inputs['Roughness'].default_value=.095
s.render.fps=24
s.frame_start=1
s.frame_end=240
land=next(o for o in s.objects if o.name.startswith('Shore'))
m=b.data.materials.new('Bank | wet sand and meadow')
m.diffuse_color=(.84,.84,.84,1)
m.use_nodes=True
land.data.materials[0].use_fake_user=True
land.data.materials[0]=m
t=m.node_tree
t.nodes.clear()
pos=node('NewGeometry',-1300,0)
sep=node('SeparateXYZ',-1090,390)
link(pos,0,sep,0)
def noise(scale,x,y):
 n=node('TexNoise',x,y,Scale=scale,Detail=5.0,Roughness=.65)
 link(pos,0,n,0)
 return n
patch=noise(.61,-1080,110)
grain=noise(24,-1080,-300)
offset=mathop('MULTIPLY',patch,0,.64,-820,100)
h=mathop('ADD',sep,2,0,-600,330)
link(offset,0,h,1)
color=ramp(h,0,-330,360,[(0,(.12,.092,.057)),(.32,(.205,.15,.086)),(.46,(.47,.341,.174)),(.61,(.57,.449,.254)),(.69,(.265,.275,.078)),(.81,(.13,.209,.051)),(1,(.08,.145,.039))])
variation=ramp(patch,0,-570,-60,[(.22,(.22,.31,.14)),(.48,(.68,.79,.45)),(.76,(1.5,1.28,.72))])
mult=node('MixRGB',10,250)
mult.blend_type='MULTIPLY'
mult.inputs[0].default_value=.84
link(color,0,mult,1)
link(variation,0,mult,2)
bump=node('Bump',-350,-380,Strength=.43,Distance=.075)
link(grain,0,bump,'Height')
broad=node('Bump',0,-140,Strength=.48,Distance=.19)
link(patch,0,broad,'Height')
link(bump,0,broad,'Normal')
soil=node('BsdfPrincipled',300,230,Roughness=.83)
link(mult,0,soil,0)
link(broad,0,soil,'Normal')
link(soil,0,node('OutputMaterial',650,230),0)
s.render.filepath='//../Previews/Lake_Daylight.png'
s.frame_set(1)
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_daylight.blend'))
s.render.resolution_percentage=50
s.cycles.samples=9
for cam,name in [('Master | reference overlay','Daylight'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('Lake_'+name+'.png'))
 b.ops.render.render(write_still=True)
print('W',n.inputs['W'].default_value)
s.frame_set(120)
print('W',n.inputs['W'].default_value)

