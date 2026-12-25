"""TossJet v3 toy brand: bouncy sticker lettering + jet mascot. python3 build_v3.py <TitanOne-Regular.ttf> (OFL)"""
import sys, cairosvg
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen
F=TTFont(sys.argv[1]); G=F.getGlyphSet(); C=F.getBestCmap(); U=F['head'].unitsPerEm
ORG,BLUE,YEL,NAVY,WHITE='#FF5A1F','#22B2FF','#FFCB1F','#1B1F4B','#FFFFFF'
def letters(size=400):
    # returns [(transform, path, colour)] and total width; each letter sits on its own bounce/tilt
    k=size/U; x=0; o=[]
    for ch,rot,dy,c in zip('TOSSJET',[-7,5,-5,6,-6,4,-5],[6,-14,8,-10,10,-12,4],[YEL]*4+[WHITE]*3):
        g=G[C[ord(ch)]]; p=SVGPathPen(G); g.draw(p); b=BoundsPen(G); g.draw(b); b=b.bounds
        w=(b[2]-b[0])*k; cx=(b[0]+b[2])/2; cy=(b[1]+b[3])/2
        o.append((f'translate({x+w/2:.1f} {dy}) rotate({rot}) scale({k:.4f} {-k:.4f}) translate({-cx} {-cy})',p.getCommands(),c)); x+=w+36
    return o,x-36,k
def word():
    L,w,k=letters(); st=f'fill="{NAVY}" stroke="{NAVY}" stroke-width="{52/k:.1f}" stroke-linejoin="round"'; s=''
    for dy in range(26,-1,-2): s+=f'<g transform="translate(0 {dy})">'+''.join(f'<path transform="{t}" d="{d}" {st}/>' for t,d,_ in L)+'</g>'
    return s+''.join(f'<path transform="{t}" d="{d}" fill="{c}"/>' for t,d,c in L),w
def mascot(cx,cy,s,rot,puffs=True):
    n=f'stroke="{NAVY}" stroke-width="15" stroke-linejoin="round" stroke-linecap="round"'
    body='M-172 8 C-176 -62 -60 -104 60 -96 C152 -90 218 -42 218 6 C218 62 130 97 10 97 C-92 97 -168 72 -172 8Z'
    pf=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{WHITE}" {n}/>' for x,y,r in [(-318,38,22),(-262,14,36)]) if puffs else ''
    return f'''<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">{pf}
<path d="M-168 -26 L-200 -26 Q-214 -24 -214 6 Q-214 38 -200 40 L-160 40Z" fill="{WHITE}" {n}/>
<path d="M-150 -14 L-204 -128 Q-210 -152 -184 -152 L-146 -150 Q-128 -148 -116 -134 L-54 -66Z" fill="{BLUE}" {n}/>
<path d="M-40 -84 L-62 -132 Q-66 -150 -46 -150 L-22 -148 Q-8 -146 2 -132 L34 -84Z" fill="{BLUE}" {n}/>
<clipPath id="b"><path d="{body}"/></clipPath><path d="{body}" fill="{YEL}"/>
<g clip-path="url(#b)"><path d="M-190 52 Q20 74 240 34 L240 120 L-190 120Z" fill="{WHITE}"/><path d="M166 -110 Q196 0 160 120 L260 120 L260 -110Z" fill="{BLUE}"/></g>
<path d="{body}" fill="none" {n}/>
<ellipse cx="62" cy="-66" rx="37" ry="46" fill="{WHITE}" {n}/><ellipse cx="128" cy="-60" rx="33" ry="42" fill="{WHITE}" {n}/>
<ellipse cx="74" cy="-62" rx="17" ry="22" fill="{NAVY}"/><ellipse cx="138" cy="-57" rx="16" ry="20" fill="{NAVY}"/>
<circle cx="81" cy="-71" r="7" fill="{WHITE}"/><circle cx="144" cy="-66" r="6.5" fill="{WHITE}"/>
<path d="M72 14 Q112 30 152 10 Q150 62 112 62 Q76 60 72 14Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="9" stroke-linejoin="round"/><path d="M92 48 Q112 34 134 47 Q126 60 112 60 Q98 60 92 48Z" fill="#FF7A8A"/>
<path d="M22 26 Q-30 16 -62 40 L-148 124 Q-160 150 -130 152 L-84 151 Q-64 149 -48 136 L36 66 Q56 36 22 26Z" fill="{BLUE}" {n}/></g>'''
def svg(w,h,b,bg=None): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}">'+(f'<rect width="{w:.0f}" height="{h}" fill="{bg}"/>' if bg else '')+b+'</svg>'
def lockup():
    b,w=word(); return b+mascot(w+232,-20,1.04,-20,False),w+455
def logo(bg=None):
    b,w=lockup(); return svg(w+120,560,f'<g transform="translate(60 275)">{b}</g>',bg)
def profile(): return svg(1000,1000,mascot(512,512,1.72,-20,False),ORG)
def banner():
    b,w=lockup(); s=960/w; return svg(1640,624,f'<g transform="translate({(1640-960)/2} 215) scale({s})">{b}</g>',ORG)
for n,s in {'logo':logo(),'logo_on_orange':logo(ORG),'profile':profile(),'fb_banner':banner(),'mascot':svg(700,520,mascot(385,265,1.05,-18))}.items():
    n='tossjet_toy_'+n; open(n+'.svg','w').write(s); cairosvg.svg2png(bytestring=s.encode(),write_to=n+'.png',output_width=2000 if 'profile' in n or 'mascot' in n else 3280)
