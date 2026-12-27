const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:900}});
await p.goto('file:///home/user/Ladeblik/index.html?demo=1');await p.waitForTimeout(1200);
await p.screenshot({path:'demo-top.png'});await p.screenshot({path:'demo-full.png',fullPage:true});
console.log(await p.evaluate(()=>document.querySelector('#comparison').innerText));
console.log(await p.evaluate(()=>document.querySelector('#providerChoice').innerText));
await b.close();})();
