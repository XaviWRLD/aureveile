"""TossJet logo builder: python3 build_logo.py <Kanit-BlackItalic.ttf> (OFL font, outlined to paths)"""
import sys, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont(sys.argv[1]); G=F.getGlyphSet(); C=F.getBestCmap(); U=F['head'].unitsPerEm
NAVY,ORG,CREAM='#14213D','#FF6B1A','#FFF6E5'
def text(s,x,y,size,track=0):
    k=size/U; d=''
    for ch in s:
        g=G[C[ord(ch)]]; p=SVGPathPen(G); g.draw(TransformPen(p,(k,0,0,-k,x,y))); d+=p.getCommands(); x+=g.width*k+track
    return d,x
def jet(cx,cy,s,rot,body,glass,gap):
    # rounded toy jet, nose-up around 0,0; gap = background colour separating the body from the wings
    st=f'fill="{body}" stroke="{body}" stroke-width="8" stroke-linejoin="round"'
    half='M10 -30 L90 34 L90 50 L10 42Z M10 58 L44 84 L44 96 L10 88Z'
    return f'''<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">
<path d="{half}" {st}/><path d="{half}" transform="scale(-1 1)" {st}/>
<path d="M0 -128 C13 -100 20 -66 20 -30 L18 92 Q0 102 -18 92 L-20 -30 C-20 -66 -13 -100 0 -128Z" fill="{body}" stroke="{gap}" stroke-width="7" stroke-linejoin="round"/>
<path d="M0 -82 C9 -66 11 -44 8 -26 Q0 -18 -8 -26 C-11 -44 -9 -66 0 -82Z" fill="{glass}"/></g>'''
def svg(w,h,b,bg=None):
    r=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{r}{b}</svg>'
def wordmark(c1,c2,bg):
    a,x=text('TOSS',90,560,380,8); b,x2=text('JET',x+4,560,380,16)
    # throw path: starts under the T, sweeps below the word, climbs past the last T to the jet
    trail=f'<path d="M120 655 C560 735 1240 745 1570 655 C1735 605 1812 490 1832 345" fill="none" stroke="{c2}" stroke-width="26" stroke-linecap="round"/>'
    return f'<path d="{a}" fill="{c1}"/><path d="{b}" fill="{c2}"/>'+trail+jet(1851,205,1.15,10,c1,bg,bg)
def icon():
    # one tapered swoosh curving up into a large jet; stays inside a circular crop
    sw=f'<path d="M366 588 C318 646 226 664 138 588 C196 768 362 776 430 640Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="12" stroke-linejoin="round"/>'
    return f'<g transform="translate(-25 -30) scale(1.15)">'+sw+jet(565,425,2.7,42,CREAM,NAVY,ORG)+'</g>'
def profile():
    # clean version: jet only, optically centred for the circular crop
    return jet(484,528,3.25,42,CREAM,NAVY,ORG)
def banner():
    # 1640x624 Facebook cover. Phones crop to the middle ~1100 px and the profile photo covers the bottom, so content sits centre/upper
    a,x=text('TOSS',0,0,190,4); b,x2=text('JET',x+2,0,190,8)
    w=x2+142; ox=(1640-w)/2
    return (f'<g transform="translate({ox} 300)"><path d="{a}" fill="{CREAM}"/><path d="{b}" fill="{ORG}"/>{jet(x2+80,-62,.6,42,CREAM,NAVY,NAVY)}</g>')
out={'tossjet_logo':svg(2060,800,wordmark(NAVY,ORG,'#FFFFFF')),
 'tossjet_logo_on_cream':svg(2060,800,wordmark(NAVY,ORG,CREAM),CREAM),
 'tossjet_logo_on_navy':svg(2060,800,wordmark(CREAM,ORG,NAVY),NAVY),
 'tossjet_icon':svg(1000,1000,icon(),ORG),
 'tossjet_profile_clean':svg(1000,1000,profile(),ORG),
 'tossjet_fb_banner_clean':svg(1640,624,banner(),NAVY)}
for n,s in out.items():
    open(n+'.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'.png',output_width=2000 if 'icon' in n or 'profile' in n else 3280 if 'banner' in n else 3600)
