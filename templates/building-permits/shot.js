// usage: node shot.js [out.png]   (reads post.html + post-content.js in this folder)
const {chromium}=require('playwright'),path=require('path');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'post.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const o=await p.evaluate(()=>{const i=document.querySelector('.in');return i.scrollHeight-i.clientHeight});if(o>0)console.error('OVERFLOW',o,'px: shorten the text');
await p.screenshot({path:process.argv[2]||'post.png'});await b.close()})();
