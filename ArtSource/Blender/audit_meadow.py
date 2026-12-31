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
for o in b.data.collections['01 | Grass Medium 01 • Poly Haven'].objects:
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
  counts['risk']+=int(R>.405 or mask[w,u]<=0)
  counts['offground']+=int(q>ground(x,y)+.001 or q<0)
  counts['tufts']+=1
  heights.append(high*sz)
print('CLUMP AUDIT',counts,maxR,np.percentile(heights,[0,10,50,90,100]),flush=True)
prefs=b.context.preferences.addons['cycles'].preferences
try:
 prefs.compute_device_type='CUDA';prefs.refresh_devices()
 for dev in prefs.devices:dev.use=dev.type=='CUDA'
 if any(dev.use for dev in prefs.devices):s.cycles.device='GPU'
except:pass
s.render.use_persistent_data=True
s.cycles.samples=6
s.cycles.use_denoising=True
s.render.resolution_percentage=100

from mathutils import Vector
s.render.resolution_x=840;s.render.resolution_y=440
s.cycles.samples=16
cam=s.camera;cam.data.lens=38
for eye,target,name in [((-.9,6.2,1.75),(1.6,9.25,.35),'Bank'),((0,13,1.8),(0,7,1.05),'Return'),((-7,55,2.5),(2,52,.2),'Far')]:
 cam.location=eye;cam.rotation_euler=(Vector(target)-cam.location).to_track_quat('-Z','Y').to_euler()
 s.render.filepath=str(D.parent/'Previews'/('Meadow_'+name+'.png'))
 b.ops.render.render(write_still=True)
