const {chromium}=require('playwright'),fs=require('fs');
const ic={foam:'<path d="M50 10C70 34 82 48 82 64a32 32 0 0 1-64 0C18 48 30 34 50 10z"/><path d="M36 66a15 15 0 0 0 14 14"/>'.replace(/.*/,'<path d="M84 14C46 14 18 34 18 66c0 6 2 12 4 16"/><path d="M84 14c2 38-16 58-44 58-6 0-12-2-16-4"/><path d="M20 86c8-22 22-36 40-46"/>'),
remote:'<path d="M50 30V8"/><rect x="8" y="30" width="84" height="52" rx="22"/><circle cx="32" cy="56" r="9"/><circle cx="68" cy="56" r="9"/>',
toss:'<path d="M10 84C24 48 46 32 80 28"/><path d="M58 12l24 16-18 22"/>',size:'<path d="M8 32v36M92 32v36M8 50h84M22 38L8 50l14 12M78 38l14 12-14 12"/>'};
const B=[['toss','Toss to launch','Throw it, then fly it'],['remote','Two-stick remote','One for power, one to steer'],['foam','Light foam body','Two rear propellers'],['size','Fits in one hand','10.4 x 8.1 inches']];
const ben=B.map(([k,t,s])=>`<div class="b"><div class="i"><svg viewBox="0 0 100 100">${ic[k]}</svg></div><div><b>${t}</b><span>${s}</span></div></div>`).join('');
let rays='';for(let i=0;i<24;i++){const a=i*15*Math.PI/180,c=a+7.5*Math.PI/180,r=4000;rays+=`<path d="M1650 1150L${1650+r*Math.cos(a)} ${1150+r*Math.sin(a)}L${1650+r*Math.cos(c)} ${1150+r*Math.sin(c)}z"/>`}
const head='<meta charset=utf8><link rel=stylesheet href=art.css>';
const logo='../v3_toy/tossjet_toy_logo.svg';
const front=`${head}<body style="width:3000px;height:2400px;background:radial-gradient(circle at 55% 48%,#FF8A3D 0,#FF5A1F 45%,#E8430C 100%)">
<svg style="position:absolute;inset:0" width=3000 height=2400><g fill="#FFCB1F" opacity=".16">${rays}</g>
<path d="M-50 1640C500 1600 1000 1450 1560 1130" stroke="#fff" stroke-width="54" fill="none" stroke-linecap="round" opacity=".95"/><path d="M-50 1480C420 1460 860 1340 1380 1090" stroke="#FFCB1F" stroke-width="34" fill="none" stroke-linecap="round"/>
<path d="M0 1690C900 1850 2100 1790 3000 1530V2400H0z" fill="#FFCB1F"/><path d="M0 1740C900 1900 2100 1840 3000 1580V2400H0z" fill="#1B1F4B"/></svg>
<img src="${logo}" style="position:absolute;left:110px;top:70px;width:2700px">
<div style="position:absolute;left:180px;top:730px;font:84px/1 R;color:#1B1F4B;background:#FFCB1F;padding:30px 54px;border-radius:90px">Remote control foam jet</div>
<img src="jet_clean.png" style="position:absolute;left:1150px;top:600px;width:1580px;transform:scaleX(-1) rotate(58deg);filter:drop-shadow(20px 60px 30px #7a1f0088) contrast(1.08) brightness(1.08)">
<div style="position:absolute;left:0;right:0;bottom:80px;padding:0 140px 0 170px;display:grid;grid-template-columns:1fr 1fr;gap:30px 60px;transform:scale(1)">${ben}</div></body>`;
const side=`${head}<body style="width:3000px;height:700px;background:#FF5A1F"><svg style="position:absolute;inset:0" width=3000 height=700><path d="M1900 0H3000V700H1500z" fill="#1B1F4B"/><path d="M1840 0H1900L1500 700H1440z" fill="#FFCB1F"/></svg>
<img src="${logo}" style="position:absolute;left:90px;top:120px;width:1500px"><div style="position:absolute;left:150px;top:520px;font:74px/1 R;color:#1B1F4B">Toss it. Fly it. Try to share it.</div>
<img src="jet_clean.png" style="position:absolute;left:1990px;top:60px;width:850px;transform:scaleX(-1) rotate(35deg)"></body>`;
(async()=>{const b=await chromium.launch();for(const[n,h,W,H]of[['box_front',front,3000,2400],['box_side',side,3000,700]]){fs.writeFileSync(n+'.html',h);const p=await b.newPage({viewport:{width:W,height:H}});await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:n+'.png'})}await b.close()})()
