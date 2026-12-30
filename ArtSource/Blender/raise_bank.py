import numpy as np
from pathlib import Path
base=Path(__file__).parent
v=np.load(base/'rolling_base.npy')
x,y,z=v.T.reshape(3,490,321)
def g(cx,cy,w,h):
 return np.exp(-.5*(((x-cx)/w)**2+((y-cy)/h)**2))
def fade(t):
 t=t.clip(0,1)
 return t*t*(3-2*t)
def smooth(a,r):
 w=np.exp(-.5*(np.arange(-3*r,3*r+1)/r)**2)
 for axis in [0,1]:
  a=np.apply_along_axis(lambda t:np.convolve(np.pad(t,3*r,mode='edge'),w/w.sum(),'valid'),axis,a)
 return a
up=(1.29*g(25,39,7,9)+3.12*g(23,59,8,10)+.22*g(22,28,6,6))*fade(z/2.1)
down=(1.6*g(-4,24.5,9,6)+.85*g(7,39,5,13)+.85*g(2,60,9,12))*fade(-z/2.1)
z+=smooth(up-down,8)*fade((abs(z)-.12)/.8)
sign=np.sign(z)
a=abs(z)
for _ in range(32):
 p=np.pad(a,1,mode='edge')
 for i,j in [(0,1),(1,0),(-1,0),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]:
  np.minimum(a,p[1+i:491+i,1+j:322+j]+.128*(i*i+j*j)**.5,out=a)
z[:]=sign*a
z+=(smooth(z,4)-z)*fade((abs(z)-.14)/1.1)
slope=np.degrees(np.arctan(np.hypot(*np.gradient(z,.2))))
print(z.min(),z.max(),np.percentile(slope,[90,99,100]),slope[z>0].max(),z[235:310,180:230].min())
den=y*.99861+(3.65-z)*.05265
u=400+550*x/den
t=225+550*((3.65-z)*.99861-y*.05265)/den
print([(i,round(float(t[(abs(u-i)<3)&(y>8)].min()))) for i in range(510,800,25)])
np.save(base/'lake_depth.npy',v)



