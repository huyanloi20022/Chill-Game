const fs=require('fs'),assert=require('node:assert'),T=require('three')
const code=fs.readFileSync('game.js','utf8')
const V=(...a)=>new T.Vector3(...a), clamp=T.MathUtils.clamp,hero=new T.Group(),body=new T.Group(),arms=[new T.Group(),new T.Group()],legs=arms,rod=new T.Group(),tip=new T.Group(),float=new T.Group(),thread=new T.Line(new T.BufferGeometry().setFromPoints([V(),V(),V()])),U={bob:{value:V()}},$=()=>({style:{}}),renderer={domElement:{}}
hero.position.set(-3,.32,-2)
eval(code.slice(code.indexOf('const keys='),code.indexOf('function camera()'))+`
function step(n){for(let i=0;i<n;i++)play(.02,i*.02)}
function cast(){press();step(50);release();step(40);assert.equal(mode,'wait')}
cast();press();assert.equal(mode,'result')
cast();while(mode==='wait')step(1);step(85);assert.equal(mode,'result')
cast();while(mode==='wait')step(1);press();step(200);assert(msg.includes('đứt'))
cast();while(mode==='wait')step(1);press()
for(let i=0;i<1300&&mode==='fight';i++){held=tension<.65;step(1)}
assert.equal(caught,1)
for(let i=0;i<90;i++)assert(zone(6.5-i*.025,-i*.098))
assert(!zone(3,-3));assert(!zone(0,4))
keys.add('KeyS');step(50);keys.clear();assert(A.z>=0)
keys.add('KeyD');step(183);keys.clear()
keys.add('KeyW');step(200);keys.clear();assert(A.z<-8.35)
keys.add('KeyS');step(202);keys.clear();assert(A.z>0)
keys.add('KeyA');step(185);keys.clear()
keys.add('KeyW');step(50);keys.clear();assert(A.x<0&&A.z<-1)
console.log('Passed: round trip, early, timeout, break, catch, pier and bounds')
`)

