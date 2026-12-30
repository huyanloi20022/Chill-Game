from pathlib import Path
from math import exp,sin
from mathutils.noise import noise
import bpy, numpy as np
root=Path(__file__).resolve().parents[1]
def interp(t,keys):
 for (a,u),(b,v) in zip(keys,keys[1:]):
  if t<=b:return u+(v-u)*max(0,(t-a)/(b-a))
 return keys[-1][1]
def height(x,y):
 n=noise((x*.36,y*.36,1))
 a=.29*n+.11*noise((x*.91,y*.91,7))
 broad=noise((x*.13,y*.13,5))
 # Distances along each bank in metres
 left=interp(y,[(0,-10),(17,-12),(24,-17),(28,-18),(29,-16),(30,-15),(31,-9),(32,-6),(33,-4),(34,-1),(35,.4),(36,3.05),(37,2.4),(40,1),(43,3),(47,1),(55,-6),(80,-13)])
 right=interp(y,[(0,10),(16,7.4),(18,8.1),(20,9.55),(23,11.75),(26,13.5),(29,13.9),(32,12.4),(34,14.5),(38,15),(42,13.1),(47,14),(52,15.6),(60,11),(78,14)])
 front=interp(x,[(-12,16),(-8,17.3),(-5,16.5),(-2,15.85),(0,15.8),(2,16.7),(4,15.8),(6,14.85),(8,17.3)])+a*.72
 # Normalise steep horizontal returns to avoid a sheer wall at the point
 face=interp(x,[(-22,31),(-17,29.8),(-14,30.5),(-9,31),(-6,32),(-4,33),(-1,34),(1,35),(3.05,36)])
 dl=max(-24-x,min(y-face,3.05-x,left-x)) if y>=36 else max(interp(y,[(0,-11),(18,-15),(27,-24)])-x,min(y-face,3.05-x))
 dr=x-right
 d=max(dl,dr,-2-y+.5*sin(x*.6))+a
 cap=interp(y,[(0,4.2),(16,4.55),(26,4.6),(32,5.2),(40,4.2),(52,2.8),(74,.65)])
 if x<right:
  cap=min(cap,interp(x,[(-16,4.65),(-12,5.4),(-9,4.6),(-8,3.2),(-5,2.45),(-2,1.95),(1,1.12),(3,.55),(7,.4)])) if y>24 else cap
 slope=.76+.46*max(0,min(1,(y-24)/4))*max(0,min(1,(dl-dr)/3))
 hill=min(cap+.62*broad+.18*n,max(0,d)*slope+.22*n*min(1,max(0,d)))
 if d<0:hill=d*.43
 shore=min(.24+.05*broad,(front-y)*.4)
 bottom=max(-3.2+.18*n,shore,min(.27,(y-78)*.25))
 return max(bottom,hill)+max(0,.48-abs(bottom-hill))**2/1.92
s=bpy.context.scene
o=next(o for o in s.objects if o.type=='MESH')
v=np.empty(len(o.data.vertices)*3,dtype='f')
o.data.vertices.foreach_get('co',v)
v=v.reshape(-1,3)
before=v.copy()
for p in v:p[2]=height(float(p[0]),float(p[1]))
np.save(root/'Blender/shore.npy',v)
o.data.vertices.foreach_set('co',v.ravel())
o.data.update()
s.render.resolution_percentage=50
s.render.filepath=str(root/'Previews/Shore_v2.png')
bpy.ops.render.render(write_still=True)
# Project actual grid intersections and ridge envelope for comparison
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
(root/'Previews/Shore_compare.svg').write_text(svg+'</svg>')


