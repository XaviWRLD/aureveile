import sys
from PIL import Image,ImageDraw,ImageFont
src=Image.open('storyboard_v1_raw.png').convert('RGB'); k=src.width/1100
def F(s,w=800):
    f=ImageFont.truetype(sys.argv[1],s); f.set_variation_by_axes([w]); return f
X=[(28,357),(386,714),(743,1071)]; Y=[(29,641),(672,1284),(1315,1928)]
P=[("0.0-1.2s","WRAPPED PARCEL","Logo + sunlight on foil. Crinkle sound.","Do NOT let boy\nmoms see this",None),
("1.2-2.3s","THE CUT","Blade slices an X. Loud foil rip.","Do NOT let boy\nmoms see this",None),
("2.3-3.3s","THE RIP","4 hands pull. Beat drop on the reveal.","Do NOT let boy\nmoms see this",None),
("3.3-4.3s","WHAT YOU GET","Jet, remote, battery. Boy grabs it.","Wait for what he\ndoes to Dad...",None),
("4.3-5.8s","THE SETUP","Dad on a call. Music drops low.","\"Not now buddy,\nI'm in a meeting\"",100),
("5.8-6.8s","THE THROW","Slow-mo glide. Whoosh. Everyone waits.","Uh oh...",60),
("6.8-8.0s","THE BOOP","Soft foam nose squishes. Record scratch.","Soft foam nose\nthank goodness",10),
("8.0-9.8s","THE STARE","1 second of silence, then the boy cracks.","...",0),
("9.8-13.0s","THE TWIST + CTA","Dad won't give it back. Loops to the start.","Comment \"JET\"\nif you want one",None)]
W,H,G,N=900,1600,50,250
o=Image.new('RGB',(3*W+4*G,260+3*(H+N+G)),'#FFF6E5'); d=ImageDraw.Draw(o)
d.text((G,60),"TOSSJET  |  Reel 01: Dad's in a meeting  |  13 seconds",font=F(78,900),fill='#1B1F4B')
d.text((G,160),"Storyboard. Captions sit in the safe area, away from the app buttons.",font=F(44,600),fill='#FF5A1F')
for i,(t,h,n,c,bar) in enumerate(P):
    x0,x1=X[i%3]; y0,y1=Y[i//3]; p=src.crop(tuple(int(v*k) for v in(x0,y0,x1,y1))).resize((W,H),Image.LANCZOS); e=ImageDraw.Draw(p)
    f=F(72); y=190
    for l in c.split('\n'):
        e.text((W/2,y),l,font=f,fill='white',stroke_width=8,stroke_fill='#111',anchor='mm'); y+=88
    if bar is not None:
        e.rounded_rectangle((150,y,750,y+92),24,fill='#14162E'); e.text((180,y+30),"DAD'S PATIENCE",font=F(30),fill='white',anchor='lm'); e.text((720,y+30),f"{bar}%",font=F(30),fill='white',anchor='rm')
        e.rounded_rectangle((180,y+58,720,y+74),8,fill='#444866')
        if bar: e.rounded_rectangle((180,y+58,180+5.4*bar,y+74),8,fill='#3DDC84' if bar>50 else '#FF3B30')
    ox=G+(i%3)*(W+G); oy=260+(i//3)*(H+N+G); o.paste(p,(ox,oy))
    d.text((ox,oy+H+24),f"{i+1}. {h}",font=F(50,900),fill='#1B1F4B'); d.text((ox+W,oy+H+30),t,font=F(40,800),fill='#FF5A1F',anchor='ra')
    d.text((ox,oy+H+100),n,font=F(38,600),fill='#333')
o.save('storyboard_v1_plan.png'); o.resize((o.width//3,o.height//3)).save('/tmp/claude-0/s/394140077769/scratchpad/jet/plan.jpg'); print(o.size)
