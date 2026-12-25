import sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
A=Image.open('storyboard_v1_raw.png').convert('RGB'); B=Image.open('storyboard_v2_rc_raw.png').convert('RGB')
def F(s,w=800):
    f=ImageFont.truetype(sys.argv[1],s); f.set_variation_by_axes([w]); return f
XA=[(28,357),(386,714),(743,1071)]; YA=[(29,641),(672,1284),(1315,1928)]; YB=[(30,671),(703,1345)]
def a(i): k=A.width/1100; x,y=XA[i%3],YA[i//3]; return A.crop(tuple(int(v*k) for v in(x[0],y[0],x[1],y[1])))
def b(i): k=B.width/1100; x,y=XA[i%3],YB[i//3]; return B.crop(tuple(int(v*k) for v in(x[0],y[0],x[1],y[1])))
H1="Do NOT let boy\nmoms see this"
P=[(a(0),"0.0-1.0s","PARCEL","Logo, sun on foil, crinkle",H1,None,0),
(b(0),"1.0-1.8s","THE CUT","Slices right through the logo",H1,None,0),
(a(2),"1.8-2.6s","THE RIP","4 hands pull, beat drop",H1,None,0),
(a(3),"2.6-3.5s","WHAT YOU GET","Jet, remote, battery",H1,None,0),
(b(1),"3.5-4.7s","THUMBS DOWN","Lights on, motors whir","He figured it out\nin 10 seconds",None,1),
(b(2),"4.7-6.0s","TAKEOFF","Low chase cam, lifts off","Wait for what he\ndoes to Dad...",None,1),
(a(4),"6.0-7.0s","DAD'S ON A CALL","Music drops low","\"Not now buddy,\nI'm in a meeting\"",100,0),
(a(5),"7.0-7.8s","THE THROW","Slow-mo, motors off","Uh oh...",60,0),
(b(3),"7.8-8.8s","THE BOOP","Foam nose squishes","Soft foam nose",10,0),
(a(7),"8.8-10.0s","THE STARE","Silence, then he cracks up","...",0,0),
(b(4),"10.0-12.5s","DAD'S TURN","Banks low over the yard","5 minutes later...",None,1),
(b(5),"12.5-15.0s","TWIST + CTA","Swoops at camera, restarts","Comment \"JET\"\nif you want one",None,1)]
W,H,G,N=780,1387,44,220
o=Image.new('RGB',(4*W+5*G,270+3*(H+N+G)),'#FFF6E5'); d=ImageDraw.Draw(o)
d.text((G,56),"TOSSJET  |  Reel 01: Dad's in a meeting  |  15 seconds",font=F(82,900),fill='#1B1F4B')
d.text((G,168),"Orange tag = flown by remote. That's 7.5 of the 15 seconds.",font=F(46,600),fill='#FF5A1F')
for i,(im,t,h,n,c,bar,rc) in enumerate(P):
    p=ImageOps.fit(im,(W,H),Image.LANCZOS); e=ImageDraw.Draw(p); y=165
    for l in c.split('\n'):
        e.text((W/2,y),l,font=F(60),fill='white',stroke_width=7,stroke_fill='#111',anchor='mm'); y+=76
    if bar is not None:
        y-=8; e.rounded_rectangle((135,y,645,y+78),20,fill='#14162E'); e.text((160,y+25),"DAD'S PATIENCE",font=F(25),fill='white',anchor='lm'); e.text((620,y+25),f"{bar}%",font=F(25),fill='white',anchor='rm')
        e.rounded_rectangle((160,y+48,620,y+62),7,fill='#444866')
        if bar: e.rounded_rectangle((160,y+48,160+4.6*bar,y+62),7,fill='#3DDC84' if bar>50 else '#FF3B30')
    if rc: e.rounded_rectangle((24,H-92,214,H-24),20,fill='#FF5A1F'); e.text((119,H-58),"RC SHOT",font=F(34,900),fill='white',anchor='mm')
    ox=G+(i%4)*(W+G); oy=270+(i//4)*(H+N+G); o.paste(p,(ox,oy))
    d.text((ox,oy+H+22),f"{i+1}. {h}",font=F(42,900),fill='#1B1F4B'); d.text((ox+W,oy+H+28),t,font=F(33,800),fill='#FF5A1F',anchor='ra'); d.text((ox,oy+H+88),n,font=F(38,600),fill='#333')
o.save('storyboard_v2_plan.jpg',quality=92); B.save('storyboard_v2_rc_raw.jpg',quality=93); o.resize((o.width//3,o.height//3)).save('/tmp/claude-0/s/394140077769/scratchpad/jet/plan2.jpg')
