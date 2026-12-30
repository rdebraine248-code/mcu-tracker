// Start over, first start, the sealed theme, Doctor Strange, the pop-up, the dot, the list, wearing it. node unlock.js HTML OUT ["Title that opens it" theme]
const fs=require('fs'),{chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const [,,H,O,TI='Doctor Strange',TH='mystic']=process.argv;fs.rmSync(O,{recursive:true,force:true});fs.mkdirSync(O,{recursive:true});const b=await chromium.launch(),c=await b.newContext({viewport:{width:432,height:936},deviceScaleFactor:2,isMobile:true,hasTouch:true}),p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await c.route('http://t/**',r=>r.request().url().split('?')[0]==='http://t/'?r.fulfill({path:H,contentType:'text/html; charset=utf-8'}):r.fulfill({status:404,body:''}));
const snap=async n=>p.screenshot({path:`${O}/${n}.jpg`,type:'jpeg',quality:90}),st=()=>p.evaluate(()=>({now:THEMES.now(),has:THEMES.has(window.__th),worn:document.documentElement.classList.contains(window.__th),btn:!!document.querySelector('#thBtn.nw'),dock:!!document.querySelector('#dock [data-dock="file"].nw'),pill:document.getElementById('toast').textContent.trim().slice(0,80)}));
await p.addInitScript(TH=>{window.__th=TH;try{if(!localStorage.getItem('my-draft'))localStorage.setItem('my-draft','part');}catch(e){}},TH);   // as it is right after Start over
await p.goto('http://t/');await p.waitForTimeout(3000);await snap('0start');
for(let i=0;i<40&&!await p.evaluate(()=>!!document.getElementById('ordPick'));i++){await p.touchscreen.tap(216,420);await p.waitForTimeout(500);}
await p.waitForTimeout(500);await snap('1pick');await p.evaluate(()=>document.querySelector('[data-op="chapters"]').click());await p.waitForTimeout(3500);await snap('2home');console.log(JSON.stringify(await st()));
await p.evaluate(()=>openFile());await p.waitForTimeout(1500);await p.click('#thBtn');await p.waitForTimeout(700);await snap('3locked');
await p.click('.thl');await p.waitForTimeout(1500);await snap('3tap');console.log('tap',JSON.stringify(await st()),await p.evaluate(()=>[...document.querySelectorAll('#thPick .thr')].map(x=>x.textContent)));await p.click('.thx');await p.waitForTimeout(3000);
await p.evaluate(t=>{setAll(t,true);persist();},TI);await p.waitForTimeout(2600);await snap('4pill');console.log('watched',JSON.stringify(await st()));await p.waitForTimeout(2600);await snap('5dot');
await p.click('#thBtn');await p.waitForTimeout(900);await snap('6list');console.log('open',JSON.stringify(await st()));await p.click(`[data-th="${TH}"]`);await p.waitForTimeout(3500);await snap('7worn');await p.waitForTimeout(300);console.log('worn',JSON.stringify(await st()));
await p.evaluate(t=>{setAll(t,false);persist();},TI);await p.reload();await p.waitForFunction(()=>document.querySelector('.tile')&&document.getElementById('gate').hidden,null,{timeout:30000});await p.waitForTimeout(800);console.log('unchecked and reopened',JSON.stringify(await st()));
await b.close();})();
