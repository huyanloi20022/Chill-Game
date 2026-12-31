from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'audit_exact.py').read_text())
from mathutils import Euler
import collections
counts=collections.Counter()
mesh=land.data
mask=np.zeros((489,320),'f')
for p in mesh.polygons:
 x,y,_=p.center
 mask[round((y+11.9)*5),round((x+31.9)*5)]=mesh.attributes['Grass_Density'].data[p.index].value
maxR=0;heights=[]
mask2=np.zeros_like(mask)
for p in mesh.polygons:
 x,y,_=p.center;mask2[round((y+11.9)*5),round((x+31.9)*5)]=mesh.attributes['Reed_Suitability'].data[p.index].value
for o in b.data.collections['02 | Marsh • sedges and cattails'].objects:
 counts[o.name.split()[2]]+=len(o.data.vertices)
 m=o.data;tree=o.modifiers[0].node_group
 model=next(n for n in tree.nodes if n.type=='OBJECT_INFO').inputs['Object'].default_value
 radius=max(math.hypot(a.co.x,a.co.y) for a in model.data.vertices)
 high=max(abs(a.co.z) for a in model.data.vertices)
 for p in m.vertices:
  x,y,q=p.co;u=round((x+31.9)*5);w=round((y+11.9)*5)
  r=Euler(m.attributes['Rotation'].data[p.index].vector).to_matrix()
  sx,_,sz=m.attributes['Scale'].data[p.index].vector
  R=math.hypot(x+31.9-u*.2,y+11.9-w*.2)+radius*sx+high*sz*math.hypot(r[0][2],r[1][2])
  maxR=max(maxR,R)
  counts['risk']+=int(R>.405 or (mask[w,u]<=0 and mask2[w,u]<=.05))
  counts['offground']+=int(q>ground(x,y)+.001 or q<0)
  counts['far']+=int(y>40)
  counts['rear']+=int(y<5)
  counts['tufts']+=1
  heights.append(high*sz)
print('CLUMP AUDIT',counts,maxR,np.percentile(heights,[0,10,50,90,100]),flush=True)
from pathlib import Path
D=Path(__file__).resolve().parent
exec((D/'audit_exact.py').read_text())
import bmesh,csv
P=D.parent/'Previews'
rims={}
rows=[]
for o in rocks:
 key=o.data.name
 if key not in rims:
  bm=bmesh.new();bm.from_mesh(o.data)
  rims[key]=np.array([(e.verts[0].index,e.verts[1].index) for e in bm.edges if e.is_boundary],int).reshape(-1,2)
  bm.free()
 M=np.array(o.matrix_world)
 pts=cache[key]@M[:3,:3].T+M[:3,3]
 x,y,h=pts.T;d=h-ground(x,y)
 seg=pts[rims[key]]
 gap=-99
 if len(seg):
  for f in np.linspace(0,1,11):
   a,c,q=(seg[:,0]*(1-f)+seg[:,1]*f).T
   gap=max(gap,float((q-ground(a,c)).max()))
 rows.append((o.name,len(seg),round(gap,4) if len(seg) else '',round(float(d.min()),4),round(float(d.max()),4)))
print('RIMS',len(rows),sum(bool(j[1]) for j in rows),[j for j in rows if j[1] and j[2]>0][:6])
with open(P/'Wetlands_test.csv','w',newline='') as file:
 wr=csv.writer(file);wr.writerow(['rock','boundary_edges','max_rim_above_ground_m','min_vertex_height_m','max_vertex_height_m']);wr.writerows(rows)
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
s.cycles.samples=9
s.cycles.use_denoising=True
s.render.resolution_percentage=100
for key,name in [('Master','Master'),('west','West'),('east','East')]:
 s.camera=next(o for o in s.objects if key in o.name and o.type=='CAMERA')
 s.render.resolution_x=960 if key=='Master' else 640;s.render.resolution_y=540 if key=='Master' else 360
 s.render.filepath=str(P/('Wetlands_'+name+'.png'))
 b.ops.render.render(write_still=True)
s.camera=s.objects['Master | reference overlay']
for ex,ey,tx,ty,label in [(-13,63,1,40,'Far'),(11,77,6,50,'North'),(-2,10,1,-3,'Behind'),(-2,6,3,10,'Bank'),(24,36,16,31,'EastSlope')]:
 cam=s.camera;cam.data.lens=29
 cam.location=(ex,ey,float(ground(ex,ey))+1.55)
 cam.rotation_euler=(Vector((tx,ty,max(.2,float(ground(tx,ty)))+.2))-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/('Wetlands_'+label+'.png'))
 b.ops.render.render(write_still=True)
exec((D/'audit_banks.py').read_text().replace("Path(__file__).parent.parent","D.parent").replace("Audit_banks","Wetlands_360").replace("Audit_frame","Wetlands_frame"))
from mathutils import Vector
s.camera=s.objects['Master | reference overlay']
cam=s.camera
cam.data.lens=33
w,h=352,216
s.cycles.samples=3
s.render.resolution_x=w;s.render.resolution_y=h
views=[]
for o in rocks:
 if not o.name.startswith('rock_face'):continue
 x,y,_=o.location
 dx,dy=(0,1) if x<0 else (1,0)
 for sign in (-1,1):
  u,v=x+dx*5+sign*dy*4,y+dy*5+sign*dx*4
  views.append(((u,v,max(ground(u,v)+2.4,5.8)),(x,y,1.6)))
for j in range(12):
 a=j*math.pi/6
 views.append(((31*math.sin(a),34+43*math.cos(a),24),(0,31,0)))
for page in range((len(views)+15)//16):
 A=np.zeros((4*h,4*w,4),'f')
 for i,(eye,target) in enumerate(views[16*page:16*page+16]):
  cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
  s.render.filepath=str(P/'Wetlands_frame.png')
  b.ops.render.render(write_still=True)
  im=b.data.images.load(s.render.filepath,check_existing=False)
  a=(3-i//4)*h;c=i%4*w
  A[a:a+h,c:c+w]=np.array(im.pixels[:]).reshape(h,w,4)
  b.data.images.remove(im)
 out=b.data.images.new('Reverse',w*4,h*4,float_buffer=True)
 out.pixels.foreach_set(A.ravel())
 out.save_render(str(P/('Wetlands_reverse'+str(page)+'.png')),scene=s)
from mathutils import Vector
cam=s.objects['Master | reference overlay'];s.camera=cam
cam.data.lens=38
w,h=440,260
s.render.resolution_x=w;s.render.resolution_y=h
s.cycles.samples=4
height=(sum(o.name.startswith('rock_face') for o in rocks)+1)//2
A=np.zeros((height*h,2*w,4),'f')
for i,o in enumerate(o for o in rocks if o.name.startswith('rock_face')):
 x,y,_=o.location
 dx,dy=(0,1) if x<0 else (1,0)
 u,v=x+dx*2.7+dy*6,y+dy*2.7-dx*6
 cam.location=(u,v,max(ground(u,v)+1.55,5.5 if i<2 else 2.1))
 cam.rotation_euler=(Vector((x+dx,y+dy,1.6))-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(P/'Wetlands_side_frame.png')
 b.ops.render.render(write_still=True)
 im=b.data.images.load(s.render.filepath,check_existing=False)
 a=(height-1-i//2)*h;c=i%2*w
 A[a:a+h,c:c+w]=np.array(im.pixels[:]).reshape(h,w,4)
 b.data.images.remove(im)
out=b.data.images.new('Side',w*2,h*height,float_buffer=True)
out.pixels.foreach_set(A.ravel())
out.save_render(str(P/'Wetlands_side.png'),scene=s)
