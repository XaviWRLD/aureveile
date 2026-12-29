"""Backnest logo set. usage: build.py <Fraunces_600SemiBold.ttf> <workdir>  (then render the html files with a browser)"""
import sys,base64
F,W=sys.argv[1:3]; f=base64.b64encode(open(F,'rb').read()).decode()
CLAY,CREAM,INK='#4A7CC9','#F8FAFF','#13264D'
def mark(person,nest): return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round"><circle cx="58" cy="46" r="20" fill="{person}"/><path d="M62 84 C68 112 84 128 104 126 C122 124 130 100 146 98 C158 97 164 108 172 122" stroke="{person}" stroke-width="21"/><path d="M27 82 C28 138 62 166 108 166 C142 166 168 158 186 146" stroke="{nest}" stroke-width="17"/></g>'
css='<style>@font-face{font-family:F;src:url(data:font/ttf;base64,'+f+')}*{margin:0}body{font-family:F;font-weight:600}</style>'
def page(n,w,h,bg,body): open(f'{W}/{n}.html','w').write(f'{css}<body style="width:{w}px;height:{h}px;background:{bg}">{body}')
svg=lambda vb,w,h,b:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{b}</svg>'
pfp=svg('-35 -40 283 283',1080,1080,mark(CREAM,INK)); page('pfp',1080,1080,CLAY,pfp)
open('backnest-mark.svg','w').write(svg('10 16 194 166',776,664,mark(CLAY,INK)))
def lock(p,n,t): return svg('0 0 800 200',2400,600,f'<g transform="translate(20,8) scale(.93)">{mark(p,n)}</g><text x="222" y="137" font-size="124" letter-spacing="-3.5" fill="{t}">backnest</text>')
page('logo',2400,600,'transparent',lock(CLAY,INK,INK)); page('logo-light',2400,600,'transparent',lock(CREAM,CREAM,CREAM))
page('pfp-name',1080,1080,CREAM,svg('0 0 400 400',1080,1080,f'<g transform="translate(103,72) scale(.92)">{mark(CLAY,INK)}</g><text x="200" y="306" text-anchor="middle" font-size="62" letter-spacing="-1.5" fill="{INK}">backnest</text>'))
