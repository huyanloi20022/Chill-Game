// Shore relief, rocks and plants in metres. The playable strip stays level.
function wave(x,z){
 return Math.sin(x*1.4+Math.cos(z*1.3))*.46+Math.sin(2.1*z+x)*.29+Math.cos(4.1*x-3.7*z)*.15+Math.cos(x*11+z*8)*.1
}
function bankX(side,z){
 let far=clamp((-z-10)/29,0,1)
 return side*(9.5+Math.max(0,-z-1)*.23+.64*Math.cos(z*.53)+.38*Math.sin(z*1.14)-far*12)+far*3
}
function elevation(x,z){
 let side=Math.sign(x)||1,u=(x-bankX(side,z))*side
 let rim=clamp((z+1)/1.25,0,1)
 let rear=Math.max(0,z-14.5)
 let a=wave(x,z)
 let h=Math.max(-.5+.71*rim, .16+u*.66+.32*a)
 if(z>0&&Math.abs(x)<8.3)h=.21
 if(z<0)h=Math.max(h,-.38)
 let high=1.9+.54*a+.36*Math.sin(.54*z)
 if(z<-12) high*=clamp((z+44)/32,.03,1)
 return Math.min(high,h+rear*.65)+.04*a
}
const soil=grain('#b3a47a',false)
soil.vertexColors=true;soil.map.repeat.set(19,28)
let ground=new T.PlaneGeometry(38,64,228,384)
ground.rotateX(-Math.PI/2);ground.translate(0,0,-12)
let gp=ground.attributes.position,tints=[]
for(let i=0;i<gp.count;i++){
 let x=gp.getX(i),z=gp.getZ(i),y=elevation(x,z)
 gp.setY(i,y)
 let a=wave(x*.8,z*.8),shade=clamp(.76+.29*a+.16*wave(x*3,z*3)+x*.017,.28,.91)
 if(z>0){
 let light=clamp(.79+.074*x+.23*wave(x*1.9,z*1.9)-.13*Math.max(0,z-3),.19,1)
 let shadow=1-.64*Math.exp(-((x+3.5)**2*1.7+(z-2.48)**2*.35))
 shade*=light*shadow
 }
 let grass=clamp((Math.abs(x)-7+z*.07+a)*.8+Math.max(0,z-3)*.34,0,1)
 tints.push(shade*(1-.72*grass),shade*(1-.62*grass),shade*(1-.8*grass))
}
ground.setAttribute('color',new T.Float32BufferAttribute(tints,3));ground.computeVertexNormals()
const land=new T.Mesh(ground,soil);land.receiveShadow=true;scene.add(land)
const lithology=['#43473e','#555442','#3e433f','#5a5e4f'].map(c=>{
 let m=grain(c,false);m.vertexColors=true;m.map.repeat.set(3,2);return m
})
const stoneShapes=[],rockSites=[]
function outcrop(x,y,z,w,h,d){
 rockSites.push({x,y,z,w,h,d,angle:rand()*2})
}
for(let s of [-1,1])for(let i=0;i<136;i++){
 let z=1-rand()*36,x=bankX(s,z)+s*(rand()*3.7-.45),y=elevation(x,z)
 if(s<0&&z< -2&&z> -5.6)continue
 let w=(.24+rand()**2*2.6)*clamp((z+38)/22,.15,1)
 outcrop(x,y-.16,z,w,w*(.29+.28*rand()),w*1.24)
}
for(let i=0;i<106;i++){
 let x=rand()*19-9.5,z=rand()*.6-.52
 if(x>-6.1&&x<2.2||x>5.35&&x<7.6)continue
 let w=.07+rand()**2*.82
 outcrop(x,.042,z,w,w*.59,w*.9)
}
// Broken cliff lip and translucent falling sheets.
for(let i=0;i<16;i++)outcrop(-10.6+rand()*2,1.16,-4.6+rand()*.52,2,2.75+rand()*.86,1.25)
const waterfall=shader(new T.PlaneGeometry(1.59,2.63,36,32),`
varying vec3 p;varying vec2 uv0;
void main(){uv0=uv;p=position;p.z+=.62*(1.-uv.y*uv.y)+.085*sin(34.*uv.x);p.x+=.1*sin(uv.y*3.);p.y-=.115*uv.y*sin(uv.x*6.);gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);}`,`
void main(){
 float x=uv0.x,y=uv0.y;
 float flow=sqrt(1.01-y)-time*.84;
 x+=.011*sin(x*18.+flow*5.)+.014*sin(y*4.+x*15.);
 float f=.4+.11*sin(x*32.+sin(56.*x)+y)+.11*sin(x*291.+sin(flow*14.))+.09*sin(x*111.+flow*11.)+.07*sin(57.*flow+x*73.);
 f+=.12*sin(16.*x)+.075*sin(257.*x+flow*43.)+.1*sin(x*58.+sin(flow*11.));
 float a=smoothstep(0.,.17,min(x,1.-x))*smoothstep(-.15,.72,f+.17*(1.-y));
 gl_FragColor=vec4(mix(vec3(.23,.39,.44),vec3(.77,.89,.91),f+.16*(1.-y)),a);
}`)
waterfall.position.set(-9.09,1.24,-3.21);waterfall.rotation.y=.52
waterfall.material.transparent=true;waterfall.material.depthWrite=false;waterfall.material.side=T.DoubleSide
const spray=[]
for(let i=0;i<90;i++){
 let x=-9.32+rand()*1.49,z=-3.05+rand()*.81
 let d=.04+rand()*.21
 let o=oval(0xc7e4e3,x,.04,z,d,.07,d*1.4);o.castShadow=false;spray.push(o)
}
const verts=[],leafColors=[]
function tuft(x,y,z,h,green){
 let w=.007+rand()*.017,k=.57+.6*rand(),dx=(rand()-.5)*h*.94
 let base=new T.Color(green),mid=base.clone().multiplyScalar(k*.62),top=base.clone().multiplyScalar(k)
 let a=[x-w,y,z],b=[x+w,y,z],c=[x+dx*.29-w*.55,y+h*.58,z],d=[c[0]+w*1.1,c[1],z],e=[x+dx,y+h,z+.08]
 verts.push(...a,...b,...c,...c,...b,...d,...c,...d,...e)
 const dark=base.clone().multiplyScalar(.19)
 for(let col of [dark,dark,mid,mid,dark,mid,mid,mid,top])leafColors.push(col.r,col.g,col.b)
}
for(let i=0;i<3000;i++){
 let side=rand()<.5?-1:1,z=2-rand()*34,x=bankX(side,z)+side*(rand()*4-.24)
 if(i<1600){z=rand()*8.55;x=rand()*21-10
 if(z<3.4&&Math.abs(x)<7.8)continue
 if(x<.4&&x>-4.4&&z<6.2)continue}
 let y=elevation(x,z),a=wave(x,z)
 if(y<-.04||(a<-.51&&z<5))continue
 let h=(.2+rand()*.46)*(z>3.6?1.76:1)
 let tint=x<-5?0x46592a:a>.45?0xa3b24c:0x859b39
 if(z>3&&a>.42&&x<1)tint=0x73352e
 for(let n=0;n<17;n++)tuft(x+rand()*.4-.2,y-.11,z+rand()*.33,h*(.55+rand()*.6),tint)
}
for(let j=0;j<48;j++){
 let x=.3+rand()*6,z=4.2+rand()*1.94,h=.6+rand()*.88
 const stem=group(x,elevation(x,z),z);stem.rotation.z=(rand()-.5)*.53
 post(0x738230,0,h/2,0,.017,h,.017,stem)
 post(0x64331c,0,h,0,.059,.33,.059,stem)
}
const meadow=new T.BufferGeometry()
meadow.setAttribute('position',new T.Float32BufferAttribute(verts,3));meadow.setAttribute('color',new T.Float32BufferAttribute(leafColors,3))
scene.add(new T.Mesh(meadow,new T.MeshBasicMaterial({vertexColors:true,side:T.DoubleSide})))
