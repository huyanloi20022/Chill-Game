# Refine shoreline on evaluated terrain without changing the existing keys
terrain=next(ob for ob in s.objects if ob.type=='MESH' and ob!=lake)
v0=np.empty((157290,3),'f')
terrain.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices.foreach_get('co',v0.ravel())
grid=v0.reshape(490,321,3)
x,y,z=grid.transpose(2,0,1).copy()
def G(a,b,w,h):return np.exp(-.5*(((x-a)/w)**2+((y-b)/h)**2))
dx=.95*G(3,36,3.6,4)+3.1*G(16,46,9,7)+1.28*G(11,55,5,8)+.54*G(8,17,3,2.7)
dy=-.86*G(-7,16,4,2.3)+.66*G(0,16,2.8,2.4)+.45*G(-7,31,3,2)-.54*G(-15,30,2,3)
def interp(a,t):
 i=np.floor(t).astype(int).clip(0,a.shape[1]-2)
 j=np.arange(a.shape[0])[:,None]
 return a[j,i]+(t-i).clip(0,1)*(a[j,i+1]-a[j,i])
z=interp(z,(x-dx+32)*5)
z=interp(z.T,((y-dy+12)*5).T).T
end=77.7-.034*(x-1)**2+1.15*np.sin(.43*x)
cap=(y-end)*.24
mask=np.clip((y-66)/7,0,1)*np.clip((22-abs(x))/6,0,1)
z+=mask*np.maximum(0,1.15*np.tanh(cap/1.15)-z)
for _ in range(20):
 p=np.pad(z,1,mode='edge')
 for i,j in [(0,1),(1,0),(-1,0),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]:
  np.minimum(z,p[1+i:491+i,1+j:322+j]+.131*(i*i+j*j)**.5,out=z)
for _ in range(10):
 p=np.pad(z,1,mode='edge')
 z+=np.clip((y-63)/6,0,1)*((p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:])*.25-z)*.8
grid[:,:,2]=z
np.save(root/'Blender/waterline.npy',v0)
k=terrain.shape_key_add(name='Waterline | Z 0',from_mix=True)
k.relative_key=terrain.data.shape_keys.key_blocks[3]
k.data.foreach_set('co',v0.ravel())
k.value=1
terrain.data.shape_keys.update_tag()
bpy.context.view_layer.update()

