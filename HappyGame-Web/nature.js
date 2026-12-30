// Load the Blender library before the first frame, including when opened offline.
const bankModels=Uint8Array.from(atob('BLENDER_GLB'),s=>s.charCodeAt(0))
const placements={}
function plant(name,x,z,h,rot=rand()*6.28){
 const anchor=new T.Object3D()
 anchor.position.set(x,elevation(x,z)-.07,z)
 anchor.rotation.y=rot;anchor.scale.setScalar(h);anchor.updateMatrix()
 ;(placements[name]??=[]).push(anchor.matrix)
}
for(let s of [-1,1]){
 for(let i=0;i<13;i++){
  let z=-3-i*2.34-rand(),x=bankX(s,z)+s*(1.46+rand()*2.15)
  if((s<0&&[0,3,8,10].includes(i))||(s>0&&[1,5,6,9].includes(i)))continue
  plant('Alder'+(i%2),x,z,(.74+rand()*.61)*clamp((z+41)/23,.48,1))
 }
 for(let i=0;i<125;i++){
  let z=1-rand()*30,x=bankX(s,z)+s*(.52+rand()*2.4)
  if((s<0&&z>-6&&z<-2)||(s>0&&z>-8&&z<0&&i%5))continue
  plant(i%16?'Brush0':'Brush1',x,z,.4+rand()*1.07)
 }
 for(let i=0;i<270;i++){
  let z=rand()*33-31,x=bankX(s,z)+s*(.15+rand()*1.49)
  if(elevation(x,z)>.03)plant('Sedge',x,z,.29+rand()*.74)
 }
}
for(let i=0;i<165;i++){
 let x=rand()*18-9,z=4.3+rand()*2.84
 if(x<0&&x>-4.6&&z<6.1)continue
 plant(x<-4.7&&i%3===0?'Brush1':'Sedge',x,z,x<-4.7?.95:.68+rand()*1.08)
}
const palette={Bark:0x534f41,Shade:0x1d381c,Moss:0x46672c,Sunlit:0x6e983c,Tips:0xa3b95c,Berry:0x662939}
function loadBank(){
 return new Promise((resolve,reject)=>new T.GLTFLoader().parse(bankModels.buffer,'',({scene:library})=>{
  for(let [name,matrices] of Object.entries(placements)){
   library.getObjectByName(name).traverse(part=>{
    if(!part.isMesh)return
    let key=part.material.name
    let mat=new T.MeshLambertMaterial({color:palette[key],side:T.DoubleSide,emissive:key==='Bark'?0x060403:0x0a1004})
    if(name.startsWith("Brush"))mat.color.multiplyScalar(.72)
    let batch=new T.InstancedMesh(part.geometry,mat,matrices.length)
    matrices.forEach((m,i)=>batch.setMatrixAt(i,m))
    batch.receiveShadow=true;batch.castShadow=name.startsWith('Alder')
    batch.frustumCulled=false;scene.add(batch)
   })
  }
  for(let i=0;i<4;i++){
   let geo=library.getObjectByName('Schist'+i).geometry
   const pos=geo.attributes.position,cols=[],uv=[]
   for(let j=0;j<pos.count;j++){
    let x=pos.getX(j),y=pos.getY(j),z=pos.getZ(j)
    let light=.71+.23*wave(x*9+z*4,y*12)+.18*wave(x*24,y*27+z*17)+.66*y
    let moss=clamp((y-.21)*4+wave(x*6,z*5)*.66,0,1)
    cols.push(light*(1-.13*moss),light*(1+.12*moss),light*(1-.38*moss))
    uv.push(x+.33*z,z+.76*y)
   }
   geo.setAttribute('color',new T.Float32BufferAttribute(cols,3))
   geo.setAttribute('uv',new T.Float32BufferAttribute(uv,2))
   stoneShapes.push(geo)
  }
  for(let i=0;i<rockSites.length;i++){
   let {x,y,z,w,h,d,angle}=rockSites[i]
   let b=obj(stoneShapes[i%4],lithology[i%4],x,y,z,w,h,d)
   if(x>8&&z>-9&&z<-1)b.scale.multiplyScalar(1.36)
   b.rotation.y=angle;b.rotation.z=.19*Math.sin(i*73)
  }
  resolve()
 },reject))
}
// Planar reflection. Only terrain above the waterline is reflected.
const mirror=new T.PerspectiveCamera(),pond=new T.WebGLRenderTarget(768,432)
U.reflected={value:pond.texture}
const cut=[new T.Plane(V(0,1,0),-.014)]
let lastMirror=''
function reflectLake(){
 const key=cam.position.toArray().join(',')+cam.rotation.y+cam.aspect
 if(key===lastMirror)return
 lastMirror=key
 mirror.copy(cam);mirror.position.y*=-1;mirror.rotation.x=-cam.rotation.x
 const bank=U.bank.value
 U.bank.value=1-bank
 surface.visible=false;renderer.clippingPlanes=cut
 renderer.setRenderTarget(pond);renderer.render(scene,mirror)
 renderer.setRenderTarget(null);renderer.clippingPlanes=[];surface.visible=true
 U.bank.value=bank
}
