import bpy as b,math,random,json,os
from mathutils import Vector as V
from math import sin,cos,pi
from pathlib import Path
D=Path(__file__).resolve().parent
base=D.parents[1]/'Models/PolyHaven/grass_medium_02'
path=base/'grass_medium_02_4k.blend'
report={}
def simple(name,col,grain=False):
 m=b.data.materials.new(name);m.diffuse_color=(*col,1);m.use_nodes=True
 t=m.node_tree;bs=t.nodes.get('Principled BSDF');bs.inputs[0].default_value=(*col,1);bs.inputs['Roughness'].default_value=.81
 if grain:
  bs.inputs['Sheen Weight'].default_value=.21
  pos=t.nodes.new('ShaderNodeTexCoord');pos.location=(-980,90)
  n=t.nodes.new('ShaderNodeTexNoise');n.location=(-740,120);n.inputs['Scale'].default_value=430;n.inputs['Detail'].default_value=3
  scale=t.nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.location=(-845,230)
  scale.inputs[1].default_value=(.85,.85,.035) if name=='Stem' else (1,1,1)
  t.links.new(pos.outputs['Object'],scale.inputs[0]);t.links.new(scale.outputs[0],n.inputs[0])
  r=t.nodes.new('ShaderNodeValToRGB');r.location=(-460,300);t.links.new(n.outputs[0],r.inputs[0])
  for e,f,p in zip(r.color_ramp.elements,[.55,1.45],[.31,.69]):e.color=(*(x*f for x in col),1);e.position=p
  t.links.new(r.outputs[0],bs.inputs[0])
  bump=t.nodes.new('ShaderNodeBump');bump.location=(-350,-60);bump.inputs['Strength'].default_value=.58;bump.inputs['Distance'].default_value= .0003 if name=="Stem" else .00085
  t.links.new(n.outputs[0],bump.inputs['Height']);t.links.new(bump.outputs[0],bs.inputs['Normal'])
 return m
def tube(points,radii,mat,n=8):
 offset=len(verts);p=points[-1]-points[0];p.normalize();u=p.orthogonal().normalized();v=p.cross(u).normalized()
 for j,(center,r) in enumerate(zip(points,radii)):
  for k in range(n):
   a=2*pi*k/n;verts.append(center+r*(u*cos(a)+v*sin(a)));uv.append((0,0))
   if j:
    lo=offset+(j-1)*n;h=(k+1)%n
    faces.append((lo+k,lo+h,lo+n+h,lo+n+k));ids.append(mat)
 faces.extend([tuple(range(offset+n-1,offset-1,-1)),tuple(range(len(verts)-n,len(verts)))]);ids.extend([mat,mat])

import bmesh
from mathutils import Matrix
b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
bank=[];ribs={}
for o in sorted(b.data.objects,key=lambda o:o.name):
 if o.name not in ['grass_medium_02_'+c for c in 'abcde']:continue
 bm=bmesh.new();bm.from_mesh(o.data);layer=bm.loops.layers.uv.active
 todo=set(bm.verts)
 while todo:
  q=[min(todo,key=lambda v:v.index)];todo.remove(q[0])
  for v in q:
   for e in v.link_edges:
    u=e.other_vert(v)
    if u in todo:q.append(u);todo.remove(u)
  q.sort(key=lambda v:v.index)
  polys=sorted({f for v in q for f in v.link_faces},key=lambda f:f.index)
  vi={v:i for i,v in enumerate(q)}
  pp=[tuple(vi[l.vert] for l in f.loops) for f in polys]
  tex=[tuple(l[layer].uv) for f in polys for l in f.loops]
  pts=[v.co.copy() for v in q]
  basept=min(pts,key=lambda p:p.z)
  pts=[p-basept for p in pts];H=max(p.z for p in pts)
  bank.append((H,pts,pp,tex))
  # find short cross-blade edges to widen a blade without scaling its curvature
  ribs[id(pts)]=[]
  for v in q:
   cross={v}
   for w in list(cross):
    cross.update(e.other_vert(w) for e in w.link_edges if e.calc_length()<.012)
   for w in list(cross):
    cross.update(e.other_vert(w) for e in w.link_edges if e.calc_length()<.012)
   ribs[id(pts)].append(v.co-sum((w.co for w in cross),V())/len(cross))
 bm.free()
pools=[[g for g in bank if lo<=g[0]<hi] for lo,hi in [(0,.045),(.045,.13),(.13,.24),(.24,.32),(.32,.6)]]
print('source',list(map(len,pools)),flush=True)
profiles={}
for H,pts,pp,tex in bank:
 if H<.08:continue
 coords={i:V(uv) for i,uv in zip([v for f in pp for v in f],tex)}
 edges={tuple(sorted((a,edge_b))) for f in pp for a,edge_b in zip(f,f[1:]+f[:1])}
 short={i:{i} for i in coords}
 for a,edge_b in edges:
  if (coords[a]-coords[edge_b]).length<.025:
   both=short[a]|short[edge_b]
   for i in both:short[i]=both
 rows={min(g):sorted(g) for g in short.values()}
 row={i:min(g) for i,g in short.items()}
 neighbors={r:set() for r in rows}
 for a,edge_b in edges:
  if row[a]!=row[edge_b]:
   neighbors[row[a]].add(row[edge_b]);neighbors[row[edge_b]].add(row[a])
 ends=[i for i,n in neighbors.items() if len(n)==1]
 if len(ends)!=2 or max(map(len,neighbors.values()))>2 or min(map(len,rows.values()))<2 or max(map(len,rows.values()))>3:continue
 chain=[min(ends,key=lambda i:min(pts[j].z for j in rows[i]))]
 for i in chain:
  chain.extend(neighbors[i]-set(chain))
 if len(chain)<7:continue
 offsets={};dist=0;prev=None;axis=None
 for r in chain:
  js=rows[r];a,b0=max(((x,y) for x in js for y in js),key=lambda xy:(coords[xy[0]]-coords[xy[1]]).length)
  u=(coords[a]-coords[b0]).normalized()
  if axis and u.dot(axis)<0:u=-u
  axis=u;center=(coords[a]+coords[b0])*.5
  if prev:dist+=(center-prev).length
  prev=center
  for i in js:offsets[i]=(dist,(coords[i]-center).dot(u))
 if dist>.29:
  profiles[id(pts)]=[(offsets[i][0]/dist,offsets[i][1]) for i in range(len(pts))]
live=[g for g in bank if id(g[1]) in profiles]
print('profiles',len(live),[(round(g[0],2),len(g[1]),round(max(x[1] for x in profiles[id(g[1])]),3)) for g in live])
def specimen(index,lod):
 global verts,faces,uv,ids,rand
 verts=[];faces=[];uv=[];ids=[];luv=[]
 rand=random.Random(8261+index*97+typ*431);U=rand.uniform
 size=[.76,1,.91,.82,.96][index]
 Z=V((0,0,1))
 def polar(a,r):return V((cos(a)*r,sin(a)*r,0))
 centers=[[(0,0),(-.112,.033),(.065,-.052),(.139,.07),(-.062,-.058)],[(0,0),(.085,.044),(-.098,.018),(-.165,-.05),(.048,-.093),(.163,.079)],[(0,0),(-.109,.04),(.099,-.055),(.142,.094)]][typ]
 centers=[V((x,y,-.008))+polar(U(0,6.28),U(0,.027)) for x,y in centers]
 for ci,p in enumerate(centers):
  p.x*=[.79,.93,.81][typ];p.y*=[.86,1.04,.99][typ]
  p.z=U(-.010,-.004)
 wind=polar(U(0,6.28),U(.032,.114))
 used=set()
 for ci,origin in enumerate(centers):
  rot=U(0,6.28);power=[1,.81,.73,.53,.65,.45][ci]*U(.89,1.06) if ci else 1
  counts=[[10,10,7,4,3],[10,10,7,3,2],[7,6,4,2,1]][typ]
  for tier,num in enumerate(counts):
   for k in range(max(1,round(num*(.6+power*.44)*[.79,1,.92,.84,1.05][index]))):
    H,pts,pp,tex=leaf=rand.choice(pools[tier])
    angle=U(0,6.283)
    scale=size*power*U(.72,1.21)
    height=H*scale*[2.03,1.65,3.18][typ]
    if tier==4 and ci==0 and k==0:height=size*[.82,.68,1.26][typ]
    if tier<2:height*=.91
    elif ci or k:height*=[.92,.78,.73][typ]
    width=min([2.08,2.76,3.15][typ],height/H*[.94,1.38,.88][typ])*U(.82,1.2)
    offset=origin+polar(angle,U(.001,.018))
    tilt=polar(rot+U(-.62,.62),U(.02,.35))
    curve=polar(angle,U(-.21,.32))
    dry=rand.random() < [.07,.145,.27,.09,.15][index]*[2.4,1.08,.15,.03,0][tier]
    mat=3 if dry else rand.choice([0,0,0,0,1,2])
    keep=rand.random()
    if lod and keep>[1,.56,.24][lod] and k>0:continue
    start=len(verts);used.add(id(leaf))
    R=Matrix.Rotation(angle,3,'Z')
    for p in pts:
     t=p.z/H;v=R@V((width*p.x,width*p.y,height*t))
     v+=height*(tilt*t+wind*t*t+curve*t**3)
     verts.append(offset+v);uv.append((0,0))
    faces.extend(tuple(start+j for j in f) for f in pp);ids.extend([mat]*len(pp));luv.extend(tex)
 # Supplementary green blades all retain native per-loop UVs and cross sections.
 r=random.Random(719+index+typ*41);U=r.uniform
 for ci,root in enumerate(centers):
  fan=U(0,2*pi);power=[1,.9,.81,.69,.73,.62][ci]
  for j in range([17,19,14][typ]):
   leaf=r.choice(live)
   H,pts,pp,tex=leaf;used.add(id(leaf))
   a=fan+r.choice([0,pi])+U(-.39,.39) if typ==2 else U(0,6.28)
   origin=root+polar(a,U(.002,.022))
   d=polar(a,1);side=polar(a+pi/2,1)
   high=j%3!=0
   h=size*power*[.82,.65,1.29][typ]*U(.57,1.04)*(1 if high else .83)
   wide=U(.73,1.25)*[.94,1.38,1.94][typ]
   spread=[.8,1.52,.52][typ]*U(.57,1.12)
   bend=U(.016,.17) if high else U(.22,.52)
   if typ==1:bend+=.36 if not high else .22*(j%2)
   elif typ==0 and not high:bend+=.18
   k=U(.45,.83);fold=U(.08,.38) if r.random()<.19 else 0
   phi=U(0,6.28);rot=Matrix.Rotation(phi,3,'Z')
   mat=r.choice([0,0,0,0,1,2,3] if index==2 else [0,0,0,0,1,2])
   twist=U(-1.55,1.55);wave=U(.014,.048)
   if j>=[20,12,6][lod]:continue
   start=len(verts)
   for t,x in profiles[id(pts)]:
    knee=max(0,t-k)**2*fold
    v=origin+h*(Z*(t-bend*t**3.6-knee)+d*(spread*(.10*t+.49*t*t)+knee*.5)+wind*t*t+side*(wave*t*sin(6*t+phi)))
    roll=a+twist*t+.18*sin(5*t+phi)
    v+=polar(roll+pi/2,x*wide*(1-.39*t**5))+polar(roll,-abs(x)*wide*[.13,.38,.16][typ])
    verts.append(v);uv.append((0,0))
   dz=min(0.,-.005-min(v.z for v in verts[start:]))
   for v in verts[start:]:v.z+=dz
   faces.extend(tuple(start+j for j in f) for f in pp);ids.extend([mat]*len(pp));luv.extend(tex)
 print(typ,index,lod,'unique source parts',len(used),flush=True)
 before=len(faces)
 U=rand.uniform
 if typ==2:
  for i in range([1,3,2,2,4][index]):
   root=centers[i];axis=(Z+polar(1.7*i+.4*index,[.067,.192,.149,.24][i])+wind*.35).normalized()
   h=[1.13,1.47,1.35,1.19,1.43][index]-[0,.183,.055,.23][i]
   R=[.018,.022,.0155,.019][i];L=[.207,.169,.228,.135][i]
   def pt(t):return root+axis*(h+t)
   m=[14,9,6][lod]
   stem=[root+axis*((h-L)*j/m)+polar(i+.72,.024*sin(pi*j/m)**2) for j in range(m+1)]
   tube(stem+[pt(-L+.008)], [.0076-.004*j/m+.0019*(j/m)**18 for j in range(m+1)]+[.004],4,[10,7,5][lod])
   tube([pt(-.01),pt(.022),pt(.055+.015*i)],[.003,.002,.00055],7,6)
   N=[32,14,8][lod];M=[24,12,8][lod]
   u=axis.orthogonal().normalized();v=axis.cross(u)
   def surface(t,a):
    r=R*(.83+.16*sin(pi*t)+.028*cos(i*3+12*t)+.022*sin(93*t+4*a)+.035*sin(8*t+3*a)+.019*sin(39*t-5*a))*(.25+.75*min(1,(min(t*1.23,1-t)*10)**.61))
    normal=u*cos(a)+v*sin(a)
    return pt(-L+L*t)+normal*r+u*(R*.105*sin(6.283*t+i*.21)),normal
   start=len(verts)
   for j in range(M+1):
    for k in range(N):
     p,_=surface(j/M,2*pi*k/N);verts.append(p);uv.append((0,0))
     if j:
      x=start+(j-1)*N;y=(k+1)%N
      faces.append((x+k,x+y,x+y+N,x+k+N));ids.append(5)
   faces.extend([tuple(range(start+N-1,start-1,-1)),tuple(range(len(verts)-N,len(verts)))]);ids.extend([5,5])
   if not lod:
    rr=random.Random(i+index*12)
    for j in range(1790):
     t=rr.uniform(.012,.988);a=rr.random()*6.283;p,n=surface(t,a)
     off=axis.cross(n)*.00058;q=len(verts)
     verts.extend([p-off-n*.00045,p+off-n*.00045,p+axis*rr.uniform(-.0005,.0024)+n*rr.uniform(.0008,.0036)*(1+.41*cos(19*t+4*a))])
     uv.extend([(0,0)]*3);faces.append((q,q+1,q+2));ids.append(8 if sin(18*t+3*a)+cos(31*t-2*a)>(1.42 if index in (2,4) else 1.92) else (6 if j%4 else 5))
 if typ==0:
  for j in range([1,4,5,2,3][index]):
   p=centers[j];axis=Z+polar(U(0,6.28),U(.07,.31));end=p+axis*size*U(.76,.98)
   tube([p,p.lerp(end,.62)+wind*.28,end],[.0018,.0011,.00038],4,5)
   for l in range(16):
    a=U(0,6.28);start=end-axis*(l*.0067+U(0,.003));u=polar(a,U(.005,.033))+Z*U(.017,.041)
    tube([start,start+u*.73,start+u],[.00037,.00145,.00017],7,4)
    if not lod:
     for sign in (-1,1):
      basepin=start+u*.52
      tip=basepin+u*(.34+.13*sin(9*l+sign))+polar(a+sign*1.3,.005)
      tube([basepin,basepin.lerp(tip,.55),tip],[.00032,.00126,.00014],7,3)
 luv.extend(uv[v] for f in faces[before:] for v in f)
 label=names[typ]+'_'+['Young','Mature','Late','Bank','Wild'][index]+'_LOD'+str(lod)
 mesh=b.data.meshes.new(label);mesh.from_pydata(verts,[],faces);mesh.update()
 for mat in mats:mesh.materials.append(mat)
 layer=mesh.uv_layers.new(name='UVMap')
 for loop in mesh.loops:layer.data[loop.index].uv=luv[loop.index]
 for f,c in zip(mesh.polygons,ids):f.material_index=c;f.use_smooth=True
 obj=b.data.objects.new(label,mesh);cols[lod].objects.link(obj)
 obj.location.x=(index-1)*spacing
 if index>=3:obj.hide_render=True;obj.hide_set(True)
 obj.asset_mark()
 report[label]=[len(mesh.loop_triangles),round(max(p.z for p in verts),3),sum(f.area==0 for f in mesh.polygons)]
 return obj
names=['TallGrass','Sedge','Cattail']
for typ,name in enumerate(names):
 b.ops.wm.read_factory_settings(use_empty=True);s=b.context.scene
 s.unit_settings.system='METRIC'
 with b.data.libraries.load(str(path),link=False) as (src,dst):dst.materials=['grass_medium_02']
 orig=dst.materials[0]
 mats=[]
 for key,dry,hue,val in [('Fresh',0,.536,.62),('Sun',0,.518,.745),('Shade',0,.548,.46),('Dry',.54,.505,.51)]:
  m=orig.copy();m.name=name+' | '+key
  n=next(n for n in m.node_tree.nodes if n.type=='GROUP')
  for socket,value in [('Dead Amount',dry),('Hue',hue),('Value',val),('Translucency',.3),('Saturation',1.16 if dry<.4 else 1),('Wetness',.055)]:n.inputs[socket].default_value=value
  m.diffuse_color=(.23,.39,.047,1) if dry<.5 else (.45,.31,.12,1)
  mats.append(m)
 mats.extend([simple('Stem',(.093,.154,.032),True),simple('Velvet',(.066,.018,.004),True),simple('Fibre',(.142,.055,.012)),simple('Seed',(.209,.164,.054)),simple('Down',(.52,.36,.19))])
 cols=[]
 for l in range(3):
  c=b.data.collections.new('LOD'+str(l)+' | '+name);s.collection.children.link(c);cols.append(c)
  c.hide_render=c.hide_viewport=l>0
 spacing=[1.02,1.04,1.28][typ]
 for i in range(5):
  for l in range(3):specimen(i,l)
 studio=b.data.collections.new('Studio | review only');s.collection.children.link(studio)
 def put(o):studio.objects.link(o);return o
 plane=b.data.meshes.new('Backdrop');plane.from_pydata([(-200,-200,0),(200,-200,0),(200,200,0),(-200,200,0)],[],[(0,1,2,3)])
 plane.materials.append(simple('Warm limestone',(.105,.127,.104)));floor=put(b.data.objects.new('Studio floor',plane));floor.hide_select=True
 cam=put(b.data.objects.new('Review',b.data.cameras.new('Review')));s.camera=cam;cam.data.type='ORTHO'
 def view(a,d,z):
  cam.data.ortho_scale=d
  target=V((0,0,z));cam.location=target+V((5*sin(a),-5*cos(a),1.18))
  cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
 view(0,spacing*3.38,[.36,.31,.685][typ])
 for loc,power,color,sz in [((-3,-4,5),490,(1,.92,.76),4),((1.4,2.5,3),660,(1,.93,.69),2.2),((4,-1,2),170,(.7,.86,1),3)]:
  lit=b.data.lights.new('Softbox','AREA');lit.energy=power;lit.color=color;lit.size=sz
  o=put(b.data.objects.new('Softbox',lit));o.location=loc;o.rotation_euler=(-V(loc)).to_track_quat('-Z','Y').to_euler()
 s.world=b.data.worlds.new('Fill');s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.43,.45,.48,1);s.view_settings.exposure=.46
 s.render.engine='CYCLES';s.cycles.samples=18;s.cycles.use_denoising=True;s.cycles.transparent_max_bounces=20
 s.render.resolution_percentage=100;s.render.resolution_x=1200;s.render.resolution_y=700
 s.view_settings.look='AgX - Medium High Contrast'
 for a in b.context.screen.areas:
  if a.type=='VIEW_3D':
   v=a.spaces.active;v.overlay.show_overlays=False;v.shading.color_type='MATERIAL';v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=10
 for im in b.data.images:
  if im.source=='FILE' and not im.packed_file:
   im.filepath=str(base/'textures'/b.path.basename(im.filepath));im.pack()
 b.context.preferences.filepaths.save_version=0
 s.render.filepath='//'+name+'.png'
 b.ops.wm.save_as_mainfile(filepath=str(D/(name+'.blend')))
 (D/'metrics.json').write_text(json.dumps(report,indent=2))
 try:
  prefs=b.context.preferences.addons['cycles'].preferences;prefs.compute_device_type='CUDA';prefs.refresh_devices()
  for dev in prefs.devices:dev.use=dev.type=='CUDA'
  if any(d.use for d in prefs.devices):s.cycles.device='GPU'
 except:pass
 b.ops.render.render(write_still=True)
 for ix,o in enumerate(cols[0].objects):
  o.hide_set(False);o.hide_render=False;o.location.x=(ix-2)*spacing
 view(0,spacing*5.38,[.36,.31,.685][typ])
 s.render.resolution_x=1900;s.render.resolution_y=590;s.render.filepath=str(D/(name+'_five.png'))
 s.cycles.samples=10
 b.ops.render.render(write_still=True)
