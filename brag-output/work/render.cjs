// usage: node render.cjs stills t1 t2 ...   |   node render.cjs all
const {chromium}=require('playwright');
const fs=require('fs');
const [mode,...rest]=process.argv.slice(2);
(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:1});
  await p.goto('http://localhost:8765/brag-output/work/stage.html');
  await p.evaluate(()=>window.ready());
  if(mode==='stills'){
    fs.mkdirSync(__dirname+'/stills',{recursive:true});
    for(const t of rest.map(Number)){ await p.evaluate(t=>setTime(t),t); await p.waitForTimeout(80);
      await p.screenshot({path:`${__dirname}/stills/t${t.toFixed(2)}.png`}); }
  } else {
    fs.mkdirSync(__dirname+'/frames',{recursive:true});
    const fps=30,N=22*fps;
    for(let i=0;i<N;i++){ await p.evaluate(t=>setTime(t),i/fps);
      await p.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
      await p.screenshot({path:`${__dirname}/frames/f${String(i).padStart(4,'0')}.png`}); }
  }
  await b.close();
})();
