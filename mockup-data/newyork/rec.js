// node rec.js mode t0 t1 firstFrame : steps the self-playing draft and saves one picture per frame
const { chromium } = require('/opt/node22/lib/node_modules/playwright');
(async()=>{const[,,mode,t0,t1,n0]=process.argv,FPS=30,b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:432,height:900},deviceScaleFactor:1.5});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,500)));
await p.addInitScript(()=>{window.__hold=1;let s=7;Math.random=()=>(s=(s*16807)%2147483647)/2147483647});await p.goto('file://'+__dirname+'/ny.html');for(let i=0;i<300&&!await p.evaluate(()=>window.__ready||window.__err);i++)await p.waitForTimeout(100);
await p.addStyleTag({content:'#boot{display:none!important}*{transition:none!important}'});
await p.evaluate(m=>{const g=document.getElementById('c').getContext('webgl2'),a=g.drawArrays,i=g.drawArraysInstanced,z=()=>{};window.__dry=(n,dt)=>{g.drawArrays=z;g.drawArraysInstanced=z;for(let k=0;k<n;k++)__t(dt);g.drawArrays=a;g.drawArraysInstanced=i};if(m==='d'){__dry(330,1/30);__pick('d')}},mode);
const a=Math.round(t0*FPS),z=Math.round(t1*FPS);if(a)await p.evaluate(n=>__dry(n,1/30),a);const s=Date.now();
for(let f=a;f<z;f++){await p.evaluate(()=>__t(1/30));await p.screenshot({path:`clip/${String(+n0+f-a).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});if(f===a+4)console.log('ms/frame',(Date.now()-s)/5)}console.log('done',mode,t0,t1);await b.close()})();
