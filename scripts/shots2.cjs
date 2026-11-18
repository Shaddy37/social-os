// Robust page + paragraph screenshots: domcontentloaded, 5 s settle, cookie dismiss, paragraph-level crops.
const fs=require('fs');const {chromium}=require('playwright');
const cfg=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const out=process.argv[3];
(async()=>{const b=await chromium.launch();
const ctx=await b.newContext({viewport:{width:1100,height:1400},deviceScaleFactor:2,locale:'en-US',userAgent:'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36'});
for(const pg of cfg.pages){const p=await ctx.newPage();
 try{await p.goto(pg.url,{waitUntil:'domcontentloaded',timeout:45000});await p.waitForTimeout(5000);
  for(const s of ['button:has-text("Accept all")','button:has-text("Accept")','button:has-text("I agree")','button:has-text("Agree")','button:has-text("Got it")','[aria-label="Close"]']){try{await p.locator(s).first().click({timeout:1200})}catch(e){}}
  await p.screenshot({path:`${out}/${pg.name}-top.png`});console.log('SHOT',pg.name+'-top','|',(await p.title()).slice(0,90));
  for(const [n,txt] of pg.needles){try{const el=p.getByText(txt,{exact:false}).first();await el.scrollIntoViewIfNeeded({timeout:7000});
    const h=await el.evaluateHandle(e=>{let x=e;while(x.parentElement&&x.getBoundingClientRect().height<70)x=x.parentElement;return x});
    await h.asElement().screenshot({path:`${out}/${n}.png`,timeout:8000});console.log('SHOT',n)}catch(e){console.log('MISS',n,(e.message||'').split('\n')[0])}}
 }catch(e){console.log('GOTO FAIL',pg.url,(e.message||'').split('\n')[0])}
 await p.close()}
await b.close()})();
