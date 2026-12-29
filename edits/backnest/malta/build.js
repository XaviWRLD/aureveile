// node build.js  -> ad_4x5.jpg (ad image with headline) and preview.jpg (how it looks in the feed)
const {chromium}=require('playwright'),fs=require('fs'),path=require('path');
const b64=f=>'data:image/'+(f.endsWith('png')?'png':'jpeg')+';base64,'+fs.readFileSync(path.join(__dirname,f)).toString('base64');
const ad=(img)=>`<html><style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;font-family:Inter;overflow:hidden}
img{width:1080px;height:1350px;object-fit:cover}.t{position:absolute;top:70px;left:0;width:1080px;text-align:center;line-height:1.42}
.t span{background:#fff;color:#111;font-weight:700;font-size:58px;padding:8px 24px;border-radius:14px;box-decoration-break:clone;-webkit-box-decoration-break:clone}</style>
<img src="${img}"><div class="t"><span>Żewġek jispiċċa rieqed<br>fuq is-sufan kull lejl?</span></div></html>`;
const copy=fs.readFileSync(path.join(__dirname,'copy_mt.txt'),'utf8').trim().split('\n\n').map(p=>`<p>${p.replace(/\n/g,'<br>')}</p>`).join('');
const post=(img)=>`<html><style>*{margin:0;box-sizing:border-box}body{width:1080px;background:#fff;font-family:Inter;color:#080809}
.h{display:flex;gap:24px;align-items:center;padding:36px 40px 20px}.h img{width:104px;height:104px;border-radius:50%}.n{font-weight:700;font-size:38px}.s{color:#65686c;font-size:30px;margin-top:4px}
.c{padding:4px 40px 28px;font-size:37px;line-height:1.38}.c p{margin-bottom:24px}.ad{display:block;width:1080px}
.f{background:#f0f2f5;padding:30px 40px;display:flex;justify-content:space-between;align-items:center;gap:30px}.f b{font-size:38px;line-height:1.25;display:block}.f i{font-style:normal;color:#65686c;font-size:30px;display:block;margin-top:8px}
.b{background:#d8dadf;border-radius:14px;padding:22px 30px;font-weight:700;font-size:32px;white-space:nowrap}</style>
<div class="h"><img src="${b64('../../../brand/backnest/backnest-pfp.png')}"><div><div class="n">Backnest Malta</div><div class="s">Sponsorjat</div></div></div>
<div class="c">${copy}</div><img class="ad" src="${img}"><div class="f"><div><b>Is-sodda, komda daqs is-sufan</b><i>€69.95 · Tħallas meta tasal</i></div><div class="b">Ibgħat messaġġ</div></div></html>`;
(async()=>{const br=await chromium.launch(),p=await br.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:2});
await p.setContent(ad(b64('photo.jpg')));await p.waitForTimeout(400);await p.screenshot({path:path.join(__dirname,'ad_4x5.jpg'),type:'jpeg',quality:92});
await p.setContent(post(b64('ad_4x5.jpg')));await p.waitForTimeout(400);await p.screenshot({path:path.join(__dirname,'preview.jpg'),type:'jpeg',quality:90,fullPage:true});await br.close()})();
