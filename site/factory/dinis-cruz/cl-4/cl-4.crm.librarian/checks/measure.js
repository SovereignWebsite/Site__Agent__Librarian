const { chromium } = require('playwright'); const fs=require('fs'); const path=require('path');
const S=process.argv[2], root=process.argv[3];
const files=process.argv.slice(4);
(async()=>{ const b=await chromium.launch();
 for (const f of files) {
  const rel='/'+path.relative(root,f).replace(/index\.html$/,'');
  for (const [w,h] of [[390,844],[1440,900]]) {
   const p=await b.newPage({viewport:{width:w,height:h}});
   await p.route('https://crm.tool.sovereignweb.site/guide/**', r=>{ const u=new URL(r.request().url()); if(u.pathname.endsWith('/')){const lf=path.join(root,u.pathname.replace(/^\//,''),'index.html'); if(fs.existsSync(lf)) return r.fulfill({body:fs.readFileSync(lf,'utf8'),contentType:'text/html'});} return r.continue(); });
   await p.goto('https://crm.tool.sovereignweb.site'+rel,{waitUntil:'networkidle'});
   const m=await p.evaluate(()=>[document.documentElement.scrollHeight,document.documentElement.scrollWidth,window.innerWidth,document.querySelectorAll('h1').length]);
   let ax='';
   if(w===390){ await p.addScriptTag({path:`${S}/axe/node_modules/axe-core/axe.min.js`}); ax=JSON.stringify(await p.evaluate(async()=>(await axe.run()).violations.map(v=>v.id))); }
   console.log(rel, w, 'height',m[0], 'sideways', m[1]>m[2], 'h1',m[3], ax);
   await p.close(); } }
 await b.close(); })();
