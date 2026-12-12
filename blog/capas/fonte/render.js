const {chromium}=require('playwright');const slugs=require('/tmp/capas/slugs.json');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1600,height:840}});
for(const s of slugs){await p.goto('file:///tmp/capas/'+s+'.html');await p.waitForTimeout(150);await p.screenshot({path:'/tmp/capas/'+s+'.png'});}
await b.close();})();
