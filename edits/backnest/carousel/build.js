// Backnest product carousel, 1080x1350 at 2x. Run: node build.js  -> de/*.jpg and en/*.jpg
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const svg=fs.readFileSync('../brand/backnest_logo.svg','utf8').replace(/<rect[^>]*>/,'').replace('viewBox="0 0 1080 1080"','viewBox="190 250 705 585"');
const T={de:{
 1:['Anlehnen statt flach liegen.','Das Stützkissen fürs Bett'],
 2:['Jede Kurve hat ihren Job.',[['Nackenrolle','für Kopf und Nacken'],['Hohes Rückenteil','damit du nicht flach liegst'],['Tiefe Mitte','hier liegt dein Rücken weich']]],
 3:['Lesen. Serien. Feierabend.','Halb sitzen, ganz entspannen.'],
 4:['Weich, aber mit Halt.','Der Schaumstoff gibt nach, wo du dich anlehnst.'],
 5:['Ein Kissen statt fünf.','Kissenberg: rutscht und fällt um','Backnest: hinlegen, anlehnen, fertig'],
 6:['Für alle, die immer auf dem Sofa einschlafen.','Auch ein schönes Geschenk.']},
en:{
 1:['Lean back instead of lying flat.','The back support pillow for your bed'],
 2:['Every curve has a job.',[['Neck roll','for your head and neck'],['Raised back','so you don’t lie flat'],['Deep middle','a soft place for your back']]],
 3:['Read. Binge. Unwind.','Half sitting, fully relaxed.'],
 4:['Soft, but it holds you.','The foam gives where you lean.'],
 5:['One pillow, not five.','Pillow pile: slides and falls over','Backnest: just lean back'],
 6:['For everyone who always falls asleep on the couch.','A lovely gift, too.']}};
const css=`@font-face{font-family:F;src:url(fraunces.woff2);font-weight:100 900}@font-face{font-family:I;src:url(inter-Regular.woff2);font-weight:400}@font-face{font-family:I;src:url(inter-SemiBold.woff2);font-weight:600}
*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;background:#f8faff;color:#13264d;font-family:I}
h1{font:600 92px/1.04 F;letter-spacing:-1.5px;font-variation-settings:"SOFT" 100,"opsz" 72;text-wrap:balance}p{font-size:42px;line-height:1.3;margin-top:22px;text-wrap:balance}
.t{position:absolute;left:72px;right:72px;top:72px}.ph{position:absolute;left:0;right:0;background-size:cover}.logo{position:absolute;right:56px;bottom:50px;width:150px}.logo svg{width:100%;display:block}
.dot{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:50%;background:#13264d;color:#fff;font:600 34px/56px I;text-align:center;border:4px solid #fff}
.k{position:absolute;left:72px;right:72px;bottom:64px;display:grid;gap:26px}.k div{display:flex;align-items:center;gap:26px;font-size:40px}.k i{flex:none;font:600 32px/58px I;width:58px;height:58px;border-radius:50%;background:#13264d;color:#fff;text-align:center}.k b{font-weight:600}
.tag{position:absolute;left:56px;padding:18px 28px;border-radius:14px;font:600 38px/1.2 I}`;
const logo=`<div class=logo>${svg}</div>`;
const S={
 1:t=>`<div class=ph style="top:0;bottom:0;background-image:url(photos/hero.jpg)"></div><div class=t><h1>${t[0]}</h1><p>${t[1]}</p></div>${logo}`,
 2:t=>`<div class=ph style="top:-60px;height:1350px;background-image:url(photos/studio.jpg);-webkit-mask-image:linear-gradient(transparent 0,#000 200px,#000 1090px,transparent 1190px)"></div><div class=t><h1>${t[0]}</h1></div><span class=dot style="left:330px;top:420px">1</span><span class=dot style="left:205px;top:520px">2</span><span class=dot style="left:665px;top:610px">3</span>
 <div class=k>${t[1].map((x,i)=>`<div><i>${i+1}</i><span><b>${x[0]}</b> ${x[1]}</span></div>`).join('')}</div>`,
 3:t=>`<div class=ph style="top:0;bottom:0;background-image:url(photos/reading.jpg)"></div><div class=t><h1>${t[0]}</h1><p>${t[1]}</p></div>`,
 4:t=>`<div class=t><h1>${t[0]}</h1><p>${t[1]}</p></div><div class=ph style="top:350px;bottom:0;background-image:url(photos/foam.jpg);background-position:50% 62%"></div>`,
 5:t=>`<div class=t><h1>${t[0]}</h1></div><div class=ph style="top:210px;height:390px;background-image:url(photos/pile.jpg);background-position:50% 44%;filter:saturate(.75)"></div><div class=ph style="top:612px;bottom:0;background-image:url(photos/hero.jpg);background-position:0 -425px"></div>
 <span class=tag style="top:236px;background:#fff">${t[1]}</span><span class=tag style="left:auto;right:44px;top:640px;max-width:430px;background:#13264d;color:#fff">${t[2]}</span>`,
 6:t=>`<div class=ph style="top:338px;bottom:0;background-image:url(photos/couple.jpg);background-position:0 -606px"></div><div class=t><h1 style="font-size:82px">${t[0]}</h1><p>${t[1]}</p></div>`};
(async()=>{const b=await chromium.launch();await Promise.all(Object.entries(T).map(async([l,t])=>{fs.mkdirSync(l,{recursive:true});const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
 for(const n in S){const f=`_${l}.html`;fs.writeFileSync(f,`<!doctype html><html lang=${l}><meta charset=utf8><style>${css}</style><body>${S[n](t[n])}`);await p.goto('file://'+path.resolve(f),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:`${l}/backnest_${l}_${n}.jpg`,type:'jpeg',quality:92})}
 fs.unlinkSync(`_${l}.html`)}));await b.close()})()
