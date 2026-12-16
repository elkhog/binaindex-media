// usage: node vid.js stills  -> stills/sN.png (end of every scene)   |   node vid.js  -> frames/f%05d.jpg at 30 fps
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');(async()=>{const b=await chromium.launch();
const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'video.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);return p};
const p=await open(),dur=await p.evaluate(()=>DUR);console.log('duration',dur,'s');
if(process.argv[2]==='stills'){fs.mkdirSync('stills',{recursive:true});const es=await p.evaluate(()=>[...document.querySelectorAll('.s')].map(s=>+s.dataset.e));
for(let i=0;i<es.length;i++){await p.evaluate(t=>seek(t),es[i]-.05);const o=await p.evaluate(i=>{const s=document.querySelectorAll('.s')[i];return s.scrollHeight-s.clientHeight},i);if(o>0)console.error('OVERFLOW scene',i,o,'px');await p.screenshot({path:`stills/s${i}.png`})}}
else{fs.rmSync('frames',{recursive:true,force:true});fs.mkdirSync('frames');const N=Math.round(dur*30),W=4;await Promise.all([...Array(W).keys()].map(async w=>{const q=w?await open():p;for(let i=w;i<N;i+=W){await q.evaluate(t=>seek(t),i/30);await q.screenshot({path:'frames/f'+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:92})}}));console.log(N,'frames')}
await b.close()})();
