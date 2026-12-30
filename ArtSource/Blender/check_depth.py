import bpy,numpy as np,math
from pathlib import Path
from mathutils import Vector
root=Path(__file__).resolve().parents[1]
s=bpy.context.scene
o=next(o for o in s.objects if o.type=='MESH')
v=np.empty((157290,3),'f')
o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v.ravel())
before=np.load(root/'Blender/rolling_base.npy')
print('Shore change',np.max(abs(v[abs(before[:,2])<.1,2]-before[abs(before[:,2])<.1,2])))
for data in [before,v]:
 z=data[:,2].reshape(490,321)
 slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
 print('Profile',z.min(),z.max(),np.percentile(slope,[90,99,100]))
s.cycles.samples=3
s.render.resolution_percentage=100
def render(name,w,h):
 s.render.resolution_x=w
 s.render.resolution_y=h
 s.render.filepath=str(root/'Previews'/name)
 bpy.ops.render.render(write_still=True)
render('Depth_Master.png',800,450)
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
out.save_render(str(root/'Previews/Depth_360.png'),scene=s)
def trace(points):
 grid=points.reshape(490,321,3)
 edge=[]
 for axis in [0,1]:
  g=grid.swapaxes(0,axis)
  p,q=g[:-1],g[1:]
  k=(p[:,:,2]>0)!=(q[:,:,2]>0)
  p,q=p[k],q[k]
  edge.extend(p+(q-p)*(p[:,2:]/(p[:,2:]-q[:,2:])))
 def project(v):
  x,y,z=v.T
  den=y*.99861+(3.65-z)*.05265
  return 400+550*x/den,225+550*((3.65-z)*.99861-y*.05265)/den
 x,y=project(np.array(edge))
 ridge=np.full(800,450.)
 x1,y1=project(points[points[:,1]>8])
 k=(x1>=0)&(x1<800)
 np.minimum.at(ridge,x1[k].astype(int),y1[k])
 return [(round(float(i),1),round(float(j),1)) for i,j in zip(x,y) if 0<i<800 and 215<j<360],ridge
import base64
pic=base64.b64encode((root/'Concepts/HappyGame_Style_Master.png').read_bytes()).decode()
svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="900" viewBox="0 0 800 450"><image width="800" height="450" href="data:image/png;base64,{pic}"/>'
for data,col in [(before,'#ff8250'),(v,'#00ffff')]:
 edge,ridge=trace(data)
 svg+=''.join(f'<circle cx="{x}" cy="{y}" r="1.1" fill="{col}"/>' for x,y in edge)
 svg+=f'<polyline fill="none" stroke="{col}" stroke-width="1.4" points="'+' '.join(f'{i},{min(ridge[max(0,i-3):i+4]):.1f}' for i in range(800))+'"/>'
 print(col,[(i,round(float(min(ridge[i-3:i+4])))) for i in range(10,800,50)])
(root/'Previews/Depth_compare.svg').write_text(svg+'</svg>')





