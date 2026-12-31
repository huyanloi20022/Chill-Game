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
 edges={tuple(sorted((a,b))) for f in pp for a,b in zip(f,f[1:]+f[:1])}
 short={i:{i} for i in coords}
 for a,b in edges:
  if (coords[a]-coords[b]).length<.025:
   both=short[a]|short[b]
   for i in both:short[i]=both
 rows={min(g):sorted(g) for g in short.values()}
 row={i:min(g) for i,g in short.items()}
 neighbors={r:set() for r in rows}
 for a,b in edges:
  if row[a]!=row[b]:
   neighbors[row[a]].add(row[b]);neighbors[row[b]].add(row[a])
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
