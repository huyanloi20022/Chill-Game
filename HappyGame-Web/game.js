const T=THREE,$=id=>document.getElementById(id), V=(...a)=>new T.Vector3(...a), clamp=(v,a,b)=>Math.min(b,Math.max(a,v))
const scene=new T.Scene(),cam=new T.PerspectiveCamera(55,.1,.045,135),renderer=new T.WebGLRenderer({antialias:true})
document.body.append(renderer.domElement)
function resize(){cam.aspect=innerWidth/innerHeight;cam.updateProjectionMatrix();renderer.setPixelRatio(Math.min(1.35,devicePixelRatio));renderer.setSize(innerWidth,innerHeight)}
onresize=resize;resize()
const tex=new T.TextureLoader().load(lake)
const U={res:{value:new T.Vector2()},img:{value:tex},time:{value:0},bank:{value:.6},shift:{value:0},bob:{value:V(100,0,0)}}
function shader(g,v,f){
 let m=new T.Mesh(g,new T.ShaderMaterial({uniforms:U,vertexShader:v,fragmentShader:'uniform vec2 res; uniform sampler2D img;uniform float time,bank,shift; uniform vec3 bob; varying vec3 p; varying vec2 uv0;'+f}))
 scene.add(m);m.frustumCulled=false;return m
}
const sky=shader(new T.PlaneGeometry(2,2),'varying vec3 p; varying vec2 uv0;void main(){uv0=uv;p=position;gl_Position=vec4(position.xy,.99999,1.);}',`
void main(){
 float x=.5+(uv0.x-.5)*.84+shift;
 float y=(1.-uv0.y)/(1.-bank);
 float edge=.491+.071*smoothstep(.12,.42,abs(x-.58));
 vec3 c=texture2D(img,vec2(x,1.-min(y,1.)*edge)).rgb;
 gl_FragColor=vec4(c,1.);
}`)
sky.renderOrder=-10
const surface=shader(new T.PlaneGeometry(180,64),`
varying vec3 p;varying vec2 uv0;
void main(){p=(modelMatrix*vec4(position,1.)).xyz;vec4 q=projectionMatrix*viewMatrix*vec4(p,1.);uv0=q.xy/q.w*.5+.5;gl_Position=q;}`,`
uniform sampler2D reflected;
float hash(vec2 a){return fract(sin(dot(a,vec2(21.27,73.51)))*43758.54);}
float noise(vec2 a){vec2 i=floor(a),r=fract(a);r=r*r*(3.-2.*r);return mix(mix(hash(i),hash(i+vec2(1,0)),r.x),mix(hash(i+vec2(0,1)),hash(i+1.),r.x),r.y);}
void main(){
 vec2 a=p.xz*vec2(1.55,19.);
 float n=noise(a+vec2(time,1.2*time))+.48*noise(a*2.7-time*1.4);
 float d=length(p.xz-bob.xz);
 float ring=sin(d*31.-time*6.)*exp(-d*2.);
 vec2 screen=gl_FragCoord.xy/res; float x=.5+(screen.x-.5)*.84+shift;
 vec2 ripple=vec2((n-.72)*.016,(n-.72)*.063+ring*.024);
 vec3 r=texture2D(reflected,clamp(vec2(screen.x,1.-screen.y)+ripple,.001,.999)).rgb;
 vec3 c=mix(vec3(.155,.355,.50),r,.43+.17*n)+.052*(n-.7)+.08*ring;
 c+=vec3(.22,.28,.33)*smoothstep(.01,.19,bank-screen.y)*exp(-abs(x-.29)*4.);
 float nearBank=abs(p.x-.4)/(9.7+max(0.,-p.z-1.)*.23);
 c*=1.-.29*smoothstep(.55,1.,nearBank);
 c*=1.-.38*(1.-smoothstep(0.,.95,length(max(abs(p.xz-vec2(-2.,-1.3))-vec2(4.,1.4),vec2(0.)))));
 c+=vec3(1.,.89,.62)*smoothstep(1.12,1.45,n)*exp(-abs(x-.365)*13.);
 gl_FragColor=vec4(c,1.);
}`)
surface.rotation.x=-Math.PI/2;surface.position.z=-12
scene.add(new T.HemisphereLight(0xfffae3,0x677e81,.77))
const sun=new T.DirectionalLight(0xffe6ae,1.05);sun.position.set(-9,14,-8);scene.add(sun)
renderer.shadowMap.enabled=true;renderer.shadowMap.type=T.PCFSoftShadowMap
sun.castShadow=true;Object.assign(sun.shadow.camera,{left:-19,right:19,top:19,bottom:-19,far:60});sun.shadow.mapSize.set(1536,1536);sun.shadow.bias=-.0004
let seed=238
function rand(){seed=seed*16807%2147483647;return seed/2147483647}
function group(x=0,y=0,z=0,parent=scene){let g=new T.Group;g.position.set(x,y,z);parent.add(g);return g}
const cube=new T.BoxGeometry(),sphere=new T.SphereGeometry(.5,16,12),cyl=new T.CylinderGeometry(.5,.5,1,12),rock=new T.DodecahedronGeometry(.5,0)
const mats=new Map()
function obj(geo,c,x,y,z,w,h,d,parent=scene){
 if(!mats.has(c))mats.set(c,c.isMaterial?c:new T.MeshLambertMaterial({color:c}))
 let o=new T.Mesh(geo,mats.get(c));o.position.set(x,y,z);o.scale.set(w,h,d);parent.add(o);o.castShadow=o.receiveShadow=true;return o
}
const box=(...a)=>obj(cube,...a),oval=(...a)=>obj(sphere,...a),post=(...a)=>obj(cyl,...a)
function grain(base,wood){
 let cv=document.createElement('canvas');cv.width=cv.height=512
 let ctx=cv.getContext('2d');ctx.fillStyle=base;ctx.fillRect(0,0,512,512)
 for(let i=0;i<35000;i++){ctx.fillStyle=rand()<.5?'#23170822':'#fff3bb1a';ctx.fillRect(rand()*512,rand()*512,rand()*3,rand()*(wood?125:4))}
 let map=new T.CanvasTexture(cv);map.wrapS=map.wrapT=T.RepeatWrapping;if(!wood)map.repeat.set(6,3)
 return new T.MeshLambertMaterial({map})
}
const woods=['#9f794d','#b28c59','#957248','#bb9863'].map(c=>grain(c,true))

function pier(x,z,w,d,angle){
 const g=group(x,0,z);g.rotation.y=angle
 box(0x4a3828,0,.145,0,w-.13,.17,d-.1,g)
 let count=Math.round((angle?d:w)/.29)
 for(let i=0;i<count;i++){
 let u=(i+.5)/count-.5
 let b=box(woods[Math.floor(rand()*4)],angle?0:u*w,.266+rand()*.009,angle?u*d:0,angle?d/count-.012:w/count-.012,.09,angle?w:d,g)
 if(angle)b.rotation.y=Math.PI/2
 }
 for(let s of [-1,1])for(let j of [-1,1])post(0x59412c,s*(w/2-.1),.41,j*(d/2-.12),.145,1.42,.145,g)
}
pier(-2,-1.32,8,2.8,0);pier(5.38,-4.4,1.85,9.35,.25)
/*LANDSCAPE*/
const boat=group(-3.5,.25,2.48);boat.rotation.y=-.16
for(let j=-12;j<=12;j++){
 let w=.68*(1-Math.pow(j/12.25,2))
 box(woods[0],0,.06,j*.15,2*w,.12,.16,boat)
 for(let s of [-1,1]){
 let rib=box(woods[2],s*w,.23+Math.abs(j)*.012,j*.15,.085,.41,.205,boat)
 rib.rotation.y=-s*j*.055;rib.rotation.z=-s*.22
 let rail=box(woods[0],s*(w+.045),.44+Math.abs(j)*.012,j*.15,.079,.04,.209,boat)
 rail.rotation.y=rib.rotation.y
 }
}
for(let z of [-.75,.75])box(woods[1],0,.34,z,1.2,.07,.25,boat)
const hero=group(-3,.32,-2),body=group(0,0,0,hero),legs=[],arms=[]
const coat=0x22514c,skin=0xc98b62,hat=0xc19a5b
for(let s of [-1,1]){
 let l=group(.115*s,.81,0,hero);legs.push(l)
 post(0x303b37,0,-.32,0,.205,.65,.20,l)
 post(0x473525,0,-.61,0,.21,.34,.21,l)
 oval(0x392a21,0,-.739,-.044,.218,.16,.34,l)
 let a=group(s*.249,1.32,0,body);arms.push(a)
 oval(coat,0,-.158,0,.214,.48,.226,a)
 oval(skin,0,-.35,-.135,.143,.16,.38,a)
 oval(skin,0,-.34,-.31,.15,.16,.18,a)
}
oval(coat,0,1.10,0,.57,.82,.413,body)
post(0x70412a,0,.89,0,.505,.105,.39,body)
oval(0xb15230,0,1.395,0,.445,.154,.43,body)
oval(skin,0,1.598,0,.374,.45,.387,body)
oval(0x38231c,0,1.647,.061,.404,.411,.356,body)
post(hat,0,1.755,0,.81,.039,.81,body)
oval(hat,0,1.806,0,.487,.295,.48,body)
post(0x79422a,0,1.815,0,.49,.063,.49,body)
box(0x6d4025,0,1.124,.218,.395,.402,.15,body)
box(0xa56637,0,1.214,.295,.394,.155,.05,body)
box(0xe4bb69,0,1.146,.324,.055,.082,.018,body)
const rod=group(.249,-.34,-.31,arms[1])
post(0x734426,0,.02,0,.047,.55,.047,rod)
post(0x282e2a,0,1.36,0,.024,2.26,.024,rod)
const tip=group(0,2.5,0,rod)
const float=group();post(0xff4423,0,.146,0,.06,.25,.06,float);oval(0xfffada,0,.052,0,.134,.18,.134,float)
const thread=new T.Line(new T.BufferGeometry().setFromPoints([V(),V(),V()]),new T.LineBasicMaterial({color:0xf5f5cd,transparent:true,opacity:.8}))
thread.frustumCulled=false;scene.add(thread)
const keys=new Set(),A=hero.position
let angle=0,castLimit=0,view=false,mode='idle',elapsed=0,power=0,tension=0,dist=0,caught=0,held=false,msg='',heading=0,wait=0
const front=()=>V(-Math.sin(angle),0,-Math.cos(angle))
function zone(x,z){
 if(x< -8.1||x>8.2||z>3.2)return 0
 if(z>=0)return 1
 if(x>=-5.79&&x<=1.79&&z>=-2.5)return 2
 let u=x-5.38,v=z+4.4
 if(Math.abs(u*Math.cos(.25)-v*Math.sin(.25))<.745&&Math.abs(u*Math.sin(.25)+v*Math.cos(.25))<4.49)return 2
 return 0
}
function change(m){mode=m;elapsed=0}
function finish(s){msg=s;held=false;change('result')}
function press(){
 if(view)view=false
 held=true
 if(mode==='idle'||mode==='result'){power=0;change('charge')}
 else if(mode==='wait')finish('Giật sớm quá · Cá đã tuột')
 else if(mode==='bite'){tension=.24;change('fight')}
}
function release(){
 held=false
 if(mode==='charge'){
 dist=4.6+power*11
 let target=A.clone().addScaledVector(front(),dist)
 if(target.z>-.35||zone(target.x,target.z)||Math.abs(target.x)>9.6)return finish('Hãy ngắm vào vùng nước trống')
 castLimit=dist;change('cast');wait=2+Math.random()*3
 }
}
onkeydown=e=>{
 if(e.repeat)return
 keys.add(e.code)
 if(e.code==='Space'){e.preventDefault();press()}
 if(e.code==='KeyR'){held=false;change('idle')}
 if(e.code==='KeyV'&&['idle','result'].includes(mode))view=!view
}
onkeyup=e=>{keys.delete(e.code);if(e.code==='Space')release()}
onblur=()=>{keys.clear();held=false;if(mode==='charge')change('idle')}
renderer.domElement.onpointermove=e=>{if(e.buttons===1&&!view&&['idle','result'].includes(mode))angle=clamp(angle-e.movementX*.003,-.57,.57)}
$('toggle').onclick=()=>{$('help').hidden=!$('help').hidden;$('toggle').blur()}
function ui(s,h,k=-1,danger=false){
 if($('status').textContent!==s)$('status').textContent=s
 if($('hint').textContent!==h)$('hint').textContent=h
 $('track').hidden=k<0
 if(k>=0){$('bar').style.width=clamp(k*100,0,100)+'%';$('bar').style.background=danger?'#ff855d':'#f6d48d'}
}
function play(dt,t){
 elapsed+=dt
 let move=false
 if(mode==='idle'||mode==='result'){
 if(!view){
 angle=clamp(angle+dt*(keys.has('ArrowLeft')-keys.has('ArrowRight'))*.76,-.57,.57)
 let x=keys.has('KeyD')-keys.has('KeyA'),z=keys.has('KeyS')-keys.has('KeyW')
 let dir=V(x,0,z).normalize().applyAxisAngle(V(0,1,0),angle)
 let dx=dir.x*dt*2.6,dz=dir.z*dt*2.6
 if(!x && z && Math.abs(angle)<.08 && A.x>4 && A.z<.15 && zone(A.x,A.z)){
 dx=z*Math.sin(.25)*dt*2.6;dz=z*Math.cos(.25)*dt*2.6
 }
 if(zone(A.x+dx,A.z+dz)){A.x+=dx;A.z+=dz}
 else if(zone(A.x+dx,A.z))A.x+=dx
 else if(zone(A.x,A.z+dz))A.z+=dz
 move=!!(x||z);A.y=zone(A.x,A.z)===2?.32:.21
 heading=move?Math.atan2(-dir.x,-dir.z):angle
 }
 ui(view?'Toàn cảnh hồ':mode==='result'?msg:'Giữ Space để lấy lực ném',view?'V · Trở lại nhân vật':mode==='result'?'Giữ Space · Ném lại':'WASD · Di chuyển     /     Kéo chuột · Ngắm')
 }else if(mode==='charge'){
 power=clamp(elapsed/1.55,0,1);ui('Lực ném  '+Math.round(power*100)+'%','Thả Space để ném',power)
 }else if(mode==='cast'){
 ui('Đang thả câu…','R · Thu cần');if(elapsed>.72)change('wait')
 }else if(mode==='wait'){
 ui('Chờ cá cắn…','Quan sát phao  ·  R để thu cần');if(elapsed>wait)change('bite')
 }else if(mode==='bite'){
 ui('Cá cắn!  Nhấn Space để giật cần','Giật trước khi cá tuột',1-elapsed/1.55,true)
 if(elapsed>1.55)finish('Cá đã tuột')
 }else if(mode==='fight'){
 let pull=Math.sin(elapsed*2.8)>.36
 tension=clamp(tension+dt*((held?.39:-.64)+(pull?.41:-.14)),0,1)
 dist+=dt*(held?(pull?-1.15:-2.75):.59)
 dist=Math.min(dist,castLimit)
 ui((tension>.72?'Nhả Space!':held?'Đang kéo':'Giữ Space kéo cá')+'  ·  '+dist.toFixed(1)+' m','Độ căng dây  '+Math.round(tension*100)+'%',tension,tension>.72)
 if(tension>=1)finish('Dây đã đứt · Hãy nhả sớm hơn')
 else if(dist<1.3||zone(A.x+front().x*dist,A.z+front().z*dist)){$('count').textContent=++caught;finish('Đã câu được cá!')}
 }
 hero.rotation.y=move?heading:angle
 let stride=move?Math.sin(t*10)*.58:0
 legs[0].rotation.x=stride;legs[1].rotation.x=-stride
 body.position.y=.018*Math.sin(t*2)+Math.abs(stride)*.06
 let lift=mode==='charge'?power:mode==='cast'?Math.max(0,1-elapsed*4):mode==='fight'?.28+.32*tension:0
 arms[1].rotation.x=.24+lift*.81;arms[0].rotation.x=.3+lift*.45-stride*.57
 rod.rotation.x=-1.35+lift*.66
 thread.visible=float.visible=['cast','wait','bite','fight'].includes(mode)
 if(float.visible){
 let a=tip.getWorldPosition(V()),b=A.clone().addScaledVector(front(),dist)
 b.y=mode==='bite'?-.17+Math.sin(t*24)*.05:.027*Math.sin(t*4)
 if(mode==='cast'){let k=clamp(elapsed/.72,0,1);b.lerp(a,1-k);b.y+=2.5*Math.sin(k*Math.PI)}
 float.position.copy(b);U.bob.value.copy(b)
 let mid=a.clone().lerp(b,.5);mid.y-=mode==='fight'?.21*(1-tension):.36
 let attr=thread.geometry.attributes.position
 ;[a,mid,b].forEach((p,i)=>attr.setXYZ(i,p.x,p.y,p.z));attr.needsUpdate=true
 }else U.bob.value.x=100
}
function camera(){
 // Cut away foreground banks when orbiting at the edge of the playable shore.

 if(view){cam.position.set(1.05,3.88,13.7);cam.rotation.set(-.048,0,0)}
 else{
 let f=front()
 cam.position.copy(A).addScaledVector(f,-5.05);cam.position.y+=3.12
 cam.position.x+=.92*Math.cos(angle);cam.position.z-=.92*Math.sin(angle)
 cam.rotation.set(-.216,angle,0,'YXZ')
 }
 cam.updateMatrixWorld()


 U.bank.value=.5+.5*V(cam.position.x- Math.tan(cam.rotation.y)*(cam.position.z+44),0,-44).project(cam).y
 U.shift.value=clamp(cam.position.x*.004-cam.rotation.y*.107,-.079,.079)
}
view=location.hash!=='#play'
let last=performance.now()
function frame(now){
 let t=now*.001,dt=clamp((now-last)/1000,0,.05);last=now
 play(dt,t);camera();
 document.body.classList.toggle('landscape',view);renderer.getDrawingBufferSize(U.res.value);U.time.value=t
 spray.forEach((o,i)=>{o.position.y=.055+Math.pow(Math.sin(t*3+i),8)*.24})
 reflectLake();renderer.render(scene,cam);requestAnimationFrame(frame)
}
loadBank().then(()=>frame(performance.now())).catch(e=>{$("error").textContent=e.message;console.error(e)})
