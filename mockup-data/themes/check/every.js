// every box: untick and retick a title, close it while the page still has work to do; node every.js ROOT theme [from to]
process.env.ROOT=require('path').resolve(process.argv[2]);const L=require('./lib.js'),[,,,T,A='0',B='999']=process.argv;
(async()=>{const x=await L.boot(T,{sat:37,dpr:1}),p=x.p;await p.quiet();await p.addStyleTag({content:'#toast,#gate{display:none!important}'});
await p.evaluate(()=>{DATA.timeline.forEach(e=>state.checks['tl::'+e.t]=true);persist();renderAll()});await L.w(400);
const ids=await p.evaluate(([a,b])=>[...DATA.chars.map(c=>['char',c.id]),...(DATA.chapters||[]).map(c=>['chap',c.id])].slice(a,b),[+A,+B]);let bad=0,n=0;
for(const [k,id] of ids){const o=await p.evaluate(([k,id])=>{const e=(k==='char'?DATA.chars:DATA.chapters).find(c=>c.id===id);try{openPanel(e,k==='char'?'char':'chap',null)}catch(x){return 'ERR '+x.message}return panel.hidden?'shut':''},[k,id]);if(o){bad++;console.log(T,id,o);continue}
 await L.w(1500);const r=await p.evaluate(async()=>{const w=t=>new Promise(r=>setTimeout(r,t)),R=()=>[...panel.querySelectorAll('li:not([inert]) .row')];panel.scrollTop=0;const i=Math.floor(R().length/2),was=R()[i].getAttribute('aria-pressed');R()[i].click();await w(450);R()[Math.min(i,R().length-1)].click();await w(600);const L=R(),last=L[L.length-1],y0=last.offsetTop,s0=panel.scrollTop,h0=panel.scrollHeight;let m=0,f=0,sc=0;
  return new Promise(ok=>{const t0=performance.now();const go=()=>{if(panel.hidden||!last.isConnected)return ok({m,f,sc,ms:Math.round(performance.now()-t0),rows:L.length});m=Math.max(m,Math.abs(last.offsetTop-y0));sc=Math.max(sc,Math.abs(panel.scrollTop-s0));f++;if(performance.now()-t0>4000)return ok({m,f,sc,stuck:1});requestAnimationFrame(go)};closePanel();requestAnimationFrame(go)})});
 n++;if(r.m>=1||r.sc>=1||r.stuck||r.f<3){bad++;console.log(T,id,JSON.stringify(r))}await L.w(350)}
console.log(T,n,'pages,',bad,'bad,',x.p.errs.length,'errors',x.p.errs.slice(0,2));await x.close();process.exit()})()
