import numpy as np
from pathlib import Path
base=Path(__file__).parent
grid=np.load(base/'shore.npy').reshape(490,321,3).astype(float)
x,y,old=grid.transpose(2,0,1).copy()
def blur(z,r):
 for i in [0,1]:
  k=int(15*r)
  w=np.exp(-.5*(np.arange(-k,k+1)/5/r)**2)
  z=np.apply_along_axis(lambda q:np.convolve(np.pad(q,k,mode='edge'),w/w.sum(),'valid'),i,z)
 return z
def G(cx,cy,w,h):
 return np.exp(-.5*(((x-cx)/w)**2+((y-cy)/h)**2))
# Signed distance to shoreline, including the shallow inlet
d=np.full(x.shape,1e5)
for a in [0,1]:
 p=grid.swapaxes(0,a)
 u,v=p[:-1],p[1:]
 m=(u[:,:,2]>0)!=(v[:,:,2]>0)
 u,v=u[m],v[m]
 for X,Y,Z in (u+(v-u)*u[:,2:]/(u[:,2:]-v[:,2:]))[::3]:
  np.minimum(d,(x-X)**2+(y-Y)**2,out=d)
d=blur(np.sqrt(d)*np.sign(old),.62)
rng=np.random.default_rng(81)
def noise(r):
 z=blur(rng.normal(size=x.shape),r)
 return z/z.std()
fine=noise(.87)
broad=noise(3)
d+=.15*fine+.2*broad
depth=2.35+1.48*G(-6,24,9,8)+.82*G(7,47,8,13)+.18*broad
under=depth*np.tanh(.34*np.minimum(d,0)/depth)
# Rolling ridge crests taper down on their outer slopes
hills=(3.9*G(-18,38,9,7)+1.6*G(-7,40,6,6)+2.7*G(-25,20,7,10)
 +3.55*G(19,24,8,10)+2.4*G(24,40,8,9)+2.6*G(15,5,8,9)
 +2.9*G(-14,4,8,8)+3.45*G(1,-8,12,6)+1.45*G(-23,61,9,14)
 +1.5*G(24,65,10,13)+.9*G(0,86,14,5))
rim=np.maximum(d,0)
plateau=np.exp(-((x/8)**4+((y-12)/6)**4))
amplitude=(.42+hills)*(1-.89*plateau)
land=amplitude*np.tanh((.49-.26*plateau)*rim/amplitude)
land+=(.135*broad+.041*fine)*np.tanh(rim/3)*(1-.93*plateau)
land+= (1.52*G(-14,39,8,6)+1.9*G(20,23,7,8)+.66*G(21,40,6,8))*np.tanh(rim/5)**2
under-=.87*G(-6,24,6,5)*np.tanh(np.minimum(d,0)/4)**2
z=blur(land+under,.83)
grid[:,:,2]=z
np.save(base/'sculpted.npy',grid.astype('f').reshape(-1,3))
for a in [old,z]:
 slope=np.degrees(np.arctan(np.hypot(*np.gradient(a,.2))))
 print(a.min(),a.max(),np.percentile(slope,[90,99,100]),a[60,160])

