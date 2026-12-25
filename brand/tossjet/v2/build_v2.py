"""TossJet v2: one-colour wordmark with the jet cut out of the O. python3 build_v2.py <Kanit-BlackItalic.ttf>"""
import sys, math, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
F=TTFont(sys.argv[1]); G=F.getGlyphSet(); C=F.getBestCmap(); U=F['head'].unitsPerEm
ORG,INK,WHITE='#FF5A1F','#121212','#FFFFFF'
def bounds(ch):
    b=BoundsPen(G); G[C[ord(ch)]].draw(b); return b.bounds
def glyph(ch,x,y,size,outer=False):
    k=size/U; p=SVGPathPen(G); t=TransformPen(p,(k,0,0,-k,x,y)); g=G[C[ord(ch)]]
    if not outer: g.draw(t); return p.getCommands()
    r=RecordingPen(); g.draw(r); cs=[]; cur=[]
    for op in r.value:
        cur.append(op)
        if op[0] in('closePath','endPath'): cs.append(cur); cur=[]
    def area(c):
        pts=[q for o in c for q in o[1] if q]; xs=[q[0] for q in pts]; return max(xs)-min(xs)
    for n,a in max(cs,key=area): getattr(t,n)(*a)
    return p.getCommands()
H=[(0,-128),(13,-100),(19,-72),(20,-44),(98,36),(98,58),(20,44),(20,64),(47,88),(47,103),(0,92)]
def jet(cx,cy,s,rot):
    a=math.radians(rot); f=lambda x,y:f'{cx+s*(x*math.cos(a)-y*math.sin(a)):.2f} {cy+s*(x*math.sin(a)+y*math.cos(a)):.2f}'
    m=[(-x,y) for x,y in H]
    d='M'+f(*H[0])+' C'+' '.join(f(*q) for q in H[1:4])+''.join(' L'+f(*q) for q in H[4:])
    d+=''.join(' L'+f(*q) for q in m[9:3:-1])+' L'+f(*m[3])+' C'+f(*m[2])+' '+f(*m[1])+' '+f(*m[0])+'Z'
    return d
def omark(x,y,size):
    k=size/U; b=bounds('O'); cx=x+k*(b[0]+b[2])/2; cy=y-k*(b[1]+b[3])/2; h=k*(b[3]-b[1])
    return glyph('O',x,y,size,True)+' '+jet(cx-h*.012,cy+h*.012,h/292,38)
KERN={'TO':8,'OS':8,'SS':8,'SJ':12,'JE':16,'ET':18}
def word(x,y,size):
    d='';w='TOSSJET'
    for i,ch in enumerate(w):
        d+=omark(x,y,size) if ch=='O' else glyph(ch,x,y,size)
        x+=G[C[ord(ch)]].width*size/U+KERN.get(w[i:i+2],0)*size/380
    b=bounds('T'); return d,x-(G[C[84]].width-b[2])*size/U
def P(d,c): return f'<path fill-rule="evenodd" d="{d}" fill="{c}"/>'
def svg(w,h,b,bg=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">'+(f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else '')+b+'</svg>'
def logo(c,bg=None):
    x0=bounds('T')[0]*400/U; d,e=word(90-x0,425,400); return svg(e+90,580,P(d,c),bg)
def profile():
    s=1130; k=s/U; b=bounds('O'); return svg(1000,1000,P(omark(500-k*(b[0]+b[2])/2,500+k*(b[1]+b[3])/2,s),WHITE),ORG)
def banner():
    # Facebook 1640x624: phones show the middle ~1110 px and the profile photo covers the bottom ~45%
    s=215; x0=bounds('T')[0]*s/U; _,e=word(0,0,s); d,_=word((1640-e-x0)/2,298,s)
    return svg(1640,624,P(d,WHITE),ORG)
out={'logo_orange':logo(ORG),'logo_black':logo(INK),'logo_white':logo(WHITE),'logo_white_on_orange':logo(WHITE,ORG),'profile':profile(),'fb_banner':banner()}
for n,s in out.items():
    n='tossjet_'+n; open(n+'.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'.png',output_width=2000 if 'profile' in n else 3280)
