import bpy as b, numpy as np,math,os,json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
D=Path(__file__).resolve().parent
s=b.context.scene
land=next(o for o in s.objects if o.name.startswith('Shore'))
deps=b.context.evaluated_depsgraph_get()
me=land.evaluated_get(deps).data
v=np.empty((157290,3),'f');me.vertices.foreach_get('co',v.ravel())
x,y,z=v.T.reshape(3,490,321)
def attr(n):
 a=np.empty(156480,'f');land.data.attributes[n].data.foreach_get('value',a.ravel());return a
den,wet,exc,reed=map(attr,['Grass_Density','Grass_Moisture','Grass_Exclusion','Reed_Suitability'])
slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
from bpy_extras.object_utils import world_to_camera_view
cam=s.camera
def proj(a,w,h):
 p=world_to_camera_view(s,cam,Vector((a,w,h)))
 return tuple(round(x,2) for x in (p.x,1-p.y))
print(cam.name,cam.data.lens,cam.rotation_euler[:])
for w in [1,2,3,4,5,6,7,8]:
 h=z[60+5*w,160]
 print(w,round(float(h),2),proj(-1,w,h),proj(1,w,h+.92),proj(0,w,h+1.15),proj(0,w,h+1.45),np.round(z[60+w*5,140:181:10],2))
