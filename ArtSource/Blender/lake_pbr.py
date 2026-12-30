import bpy as b,numpy as np
from pathlib import Path
root=Path(__file__).resolve().parents[1]
s=b.context.scene
o=next(o for o in s.objects if o.name.startswith('Shore'))
mesh=o.data
uv=mesh.uv_layers.new(name='Lake metres')
idx=np.empty(len(mesh.loops),'i')
mesh.loops.foreach_get('vertex_index',idx)
v=np.empty((len(mesh.vertices),3),'f')
mesh.vertices.foreach_get('co',v.ravel())
uv.data.foreach_set('uv',v[idx,:2].flatten())
mesh.uv_layers.active=uv
m=b.data.materials.new('Lake | 4K soil, meadow and wet edge')
m.use_nodes=True
m.diffuse_color=(.84,.84,.84,1)
o.active_material.use_fake_user=True
o.data.materials[0]=m
t=m.node_tree
t.nodes.clear()
def N(kind,x,y,label='',**kw):
 n=t.nodes.new('ShaderNode'+kind)
 n.location=(x,y)
 n.label=label
 for k,val in kw.items():n.inputs[k].default_value=val
 return n
def L(a,c,j,i=0):t.links.new(a.outputs[i],c.inputs[j])
def op(mode,a,val,x,y,label=''):
 n=N('Math',x,y,label)
 n.operation=mode
 L(a,n,0)
 if isinstance(val,(float,int)):n.inputs[1].default_value=val
 else:L(val,n,1)
 return n
def mix(a,b,f,x,y,label):
 n=N('MixShader',x,y,label)
 L(a,n,1);L(b,n,2);L(f,n,0)
 return n
def ramp(a,lo,hi,x,y,label):
 n=N('MapRange',x,y,label)
 n.interpolation_type='SMOOTHERSTEP'
 n.inputs[1].default_value=lo;n.inputs[2].default_value=hi
 L(a,n,0)
 return n
pos=N('NewGeometry',-1900,1550)
z=N('SeparateXYZ',-1650,1550)
L(pos,z,0)
slope=N('SeparateXYZ',-1650,1200)
L(pos,slope,0,'True Normal')
fine=N('TexNoise',-1650,850,Scale=1.6,Detail=5.0)
wide=N('TexNoise',-1650,460,Scale=.21,Detail=3.0)
for a in (fine,wide):L(pos,a,0)
height=op('ADD',z.outputs[2].node,0,-1380,1550)
L(z,height,0,2)
edgenoise=op('MULTIPLY',fine,.24,-1360,850)
wet=ramp(op('ADD',height,edgenoise,-1040,1550),.125,.285,-800,1550,'Mud to sand')
tilt=op('SUBTRACT',slope,1,-1370,1200)
L(slope,tilt,0,2)
steep=op('MULTIPLY',tilt,-.76,-1140,1200)
patch=op('ADD',op('MULTIPLY',wide,.65,-1350,480),edgenoise,-1100,760)
cover=op('ADD',op('ADD',height,patch,-820,900),steep,-590,1050)
grass=ramp(cover,.64,.94,-330,1100,'Patchy grass line')
uvnode=N('UVMap',-2280,-500)
uvnode.uv_map=uv.name
def layer(name,y,size,tint):
 d=root/'Textures/PolyHaven'/name/'textures'
 mapping=N('VectorMath',-1950,y,name)
 mapping.operation='SCALE'
 mapping.inputs['Scale'].default_value=1/size
 L(uvnode,mapping,0)
 def tex(key,dy):
  path=next(d.glob('*_'+key+'_4k.*'))
  im=b.data.images.load(str(path))
  if key!='diff':im.colorspace_settings.name='Non-Color'
  print(im.name,tuple(im.size))
  assert min(im.size)>=4096
  im.filepath=b.path.relpath(str(path))
  n=N('TexImage',-1660,y+dy,key)
  n.image=im
  L(mapping,n,0)
  return n
 bs=N('BsdfPrincipled',-470,y,name)
 col=N('MixRGB',-1070,y,'Tint')
 col.blend_type='MULTIPLY'
 col.inputs[0].default_value=1
 col.inputs[2].default_value=(*tint,1)
 L(tex('diff',0),col,1)
 L(col,bs,'Base Color')
 rough=op('MULTIPLY',tex('rough',-310),.61 if name=='mud_forest' else 1.,-1050,y-230)
 L(rough,bs,'Roughness')
 normal=N('NormalMap',-1110,y-540,Strength=.74)
 normal.uv_map=uv.name
 L(tex('nor_gl',-620),normal,'Color')
 bump=N('Bump',-785,y-570,Strength=.28,Distance=.021)
 L(tex('disp',-930),bump,'Height')
 L(normal,bump,'Normal')
 L(bump,bs,'Normal')
 return bs
mud=layer('mud_forest',0,2.3,(1.95,2.12,2.4))
sand=layer('forrest_sand_01',-1420,2.65,(1.6,1.48,1.13))
green=layer('leafy_grass',-2840,2.1,(.36,.82,.33))
result=mix(mix(mud,sand,wet,120,-200,'Wet shore'),green,grass,410,-460,'Meadow')
L(result,N('OutputMaterial',700,-460),0)
s.render.filepath='//../Previews/PBR_Render.png'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=str(root/'Blender/Lake_PBR.blend'))
s.render.resolution_percentage=50
s.cycles.samples=6
for cam,name in [('Master | reference overlay','Master'),('TPS | west','West'),('TPS | east','East')]:
 s.camera=s.objects[cam]
 s.render.filepath=str(root/'Previews'/('PBR_'+name+'.png'))
 b.ops.render.render(write_still=True)
