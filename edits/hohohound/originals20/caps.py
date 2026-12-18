from PIL import Image, ImageDraw, ImageFont, ImageFilter
import re, os
B="/tmp/claude-0/s/394140077769/scratchpad/"; E=B+"hm/emoji/"; C=B+"r20/cap/"
FONT="/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
def parts(ln): return [p for p in re.split(r"(\[[0-9a-f\-]+\])",ln) if p]
def render(name, lines, cy, size=96, stroke=8, maxw=960):
    while True:
        F=ImageFont.truetype(FONT,size); es=int(size*1.0); d0=ImageDraw.Draw(Image.new("RGBA",(8,8)))
        mw=max(sum(es+10 if p.startswith("[") else d0.textlength(p,font=F) for p in parts(ln)) for ln in lines)
        if mw<=maxw or size<50: break
        size-=2
    txt=Image.new("RGBA",(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(txt); emo=[]
    lh=int(size*1.2); y=cy-lh*len(lines)//2
    for ln in lines:
        ps=parts(ln); w=sum(es+10 if p.startswith("[") else d.textlength(p,font=F) for p in ps); x=540-w/2
        for p in ps:
            if p.startswith("["):
                emo.append((p[1:-1],int(x+5),int(y+size*0.12))); x+=es+10
            else:
                d.text((x,y),p,font=F,fill="white",stroke_width=stroke,stroke_fill="black"); x+=d.textlength(p,font=F)
        y+=lh
    a=txt.split()[3].filter(ImageFilter.GaussianBlur(10)).point(lambda v:int(v*0.45))
    sh=Image.new("RGBA",(1080,1920),(0,0,0,0)); sh.putalpha(a)
    out=Image.new("RGBA",(1080,1920),(0,0,0,0)); out.alpha_composite(sh,(0,6)); out.alpha_composite(txt)
    for e,x,yy in emo:
        out.alpha_composite(Image.open(E+e+".png").convert("RGBA").resize((es,es),Image.LANCZOS),(x,yy))
    out.save(C+name+".png"); return size
H={1:["Santa said ONE gift each…","the cat chose first [1f63c]"],
 2:["Santa tried to DIY","a cat toy… [1f639]"],
 3:["Our puppy’s first","Christmas gift [1f381][1f436]"],
 4:["Santa didn’t think","the cat would care [1f640]"],
 5:["Grandpa said the cats","would ignore it [1f474]"],
 6:["Santa’s homemade","cat toy lasted","2 seconds [1f639]"],
 7:["My lazy Golden hasn’t","moved all day… [1f440]"],
 8:["Why is she staring","at the blanket? [1f440]"],
 9:["Grandma made the dog","a toy… [1f475][1f602]"],
 10:["Our beagle was NOT","ready for this [1f602]"],
 11:["The puppy and the cat","finally agree [1f436][1f431]"],
 12:["Santa’s DIY dog toy","did NOT go well [1f62d]"],
 13:["POV: you turn this on","and walk away [1f602]"],
 14:["Our Golden waited","ALL year for this [1f436][1f384]"],
 15:["We opened the","puppy’s gift first [1f381]"],
 16:["Santa tried to wrap","a ball himself [1f385]"],
 17:["My cat has been","hunting these","for 3 hours [1f63c]"],
 18:["I pressed one button…","[1f42d][1f440]"],
 19:["My cat refuses","to share this [1f63c]"],
 20:["Santa’s DIY cat toy","vs the real one [1f639]"]}
for k,v in H.items(): print(k, render(f"hook{k}",v,300,96,9))
CT={"PAW":(["Comment “PAW”"],["and I’ll send you the link [1f43e]"]),
 "BALL":(["Comment “BALL”"],["for the real one [1f384][2b07-fe0f]"]),
 "HUNT":(["Comment “HUNT”"],["and I’ll DM you the link [1f42d]"]),
 "CAT":(["Comment “CAT”"],["and I’ll send you the link [1f43e]"]),
 "MOUSE":(["Comment “MOUSE”"],["for the link [1f43e][2b07-fe0f]"]),
 "POP":(["Comment “POP”"],["for the one that works [1f384]"]),
 "GIFT":(["Comment “GIFT”"],["and I’ll DM you the link [1f381]"]),
 "BIO":(["Link in bio [1f43e]"],["your dog will thank you [1f436]"])}
for k,(a,b) in CT.items(): print(k, render(f"cta_{k}_1",a,300,92,8), render(f"cta_{k}_2",b,410,70,7))
