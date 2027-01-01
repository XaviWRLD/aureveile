"""Edits of the three Backnest story Reels. The music drop lands on the reveal.
usage (in edits/backnest/de): python3 ../viral3/build_viral3.py <font.ttf> <song.mp3> <workdir with 1/2/3.mp4> <1|2|3> [de]"""
import sys,os
DE='de' in sys.argv[5:]; sys.argv=sys.argv[:5]; sys.path.insert(0,os.getcwd())
import build_de as D
from build_de import ff,W,K
src=f'{W}/{K}c.mov'   # light noise reduction on the clip sound
ff('-i',f'{W}/{K}.mp4','-c:v','copy','-af','afftdn=nr=10:nf=-42','-c:a','pcm_s16le',src)
E=lambda *l:list(l); J,M,H='\U0001F633','\U0001F4AC','\U0001F447'
CTA=E(('Kommentiere RÜCKEN',M),('für den Link',H)) if DE else E(('Comment BACK',M),('for the link',H))
def t(en,de): return de if DE else en
if K=='1':
    D.CH=130.48; b=.4695; cut=[(.80,1.85),(2.38,3.95),(4.18,4.58)]; DROP=round(sum(y-x for x,y in cut)*30)/30
    f=''.join(f'[0:v]trim={x}:{y},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={y-x-.02}:d=0.02[a{i}];' for i,(x,y) in enumerate(cut))
    f+='[v0][a0][v1][a1][v2][a2]concat=n=3:v=1:a=1[v][a];[v]fps=30[vo];'
    f+=''.join(f'[0:a]atrim={x}:{y},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={y-x-.04:.2f}:d=0.04,adelay={o}:all=1[w{i}];' for i,(x,y,o) in enumerate([(.31,.79,120),(1.96,2.37,1130)]))
    p=f'{W}/hook1.mov'; ff('-i',src,'-filter_complex',f+'[a][w0][w1]amix=inputs=3:normalize=0:duration=first[o]','-map','[vo]','-map','[o]','-c:v','libx264','-crf','14','-preset','veryfast','-threads','4','-pix_fmt','yuv420p','-c:a','pcm_s16le',p)
    name='1_Lump'; T=lambda n:DROP+n*b
    segs=[(p,0,DROP,DROP),(src,4.58,5.50,3*b),(src,5.72,7.60,4*b),(src,8.10,10.42,5*b),(src,10.68,13.50,6*b)]
    txt=[(E(('Something in our bed',None),('just moved',J)),1360,0,DROP),(E(("It's my husband",'\U0001F602')),1360,DROP,T(3)),
         (E(('He found my',None),('new pillow','\U0001F6CF\uFE0F')),1360,T(3),T(7)),(E(('Now neither of them',None),('will get up','\U0001F62D')),420,T(7),T(12)),(CTA,1360,T(12),None),
         (E(('Three...',None)),600,.12,1.10,100),(E(('Two...',None)),600,1.13,2.40,100),(E(('ONE!',None)),600,2.44,DROP+.1,100)]
if K=='2':
    D.CH=106.04; b=.721; DROP=3.0666; name='2_Cat'; T=lambda n:DROP+n*b
    segs=[(src,0,1.2666,1.2666,'crop=810:1440:110:70,'),(src,1.95,3.75,1.8),(src,3.75,5.2,2*b),(src,5.58,7.46,3*b),(src,7.72,9.88,3*b),(src,10.85,13.9,4*b)]
    txt=[(t(E(('I bought this',None),('for my husband','\U0001F381')),E(('Das war für',None),('meinen Mann','\U0001F381'))),640,0,DROP),
         (t(E(('The cat had',None),('other plans','\U0001F408')),E(('Die Katze hatte',None),('andere Pläne','\U0001F408'))),640,DROP,T(2)),
         (t(E(("She's not",None),('giving it back','\U0001F60C')),E(('Die gibt das',None),('nicht mehr her','\U0001F60C'))),1360,T(2),T(5)),
         (t(E(('He gets it when',None),('the cat says so','\U0001F62D')),E(('Er darf nur, wenn',None),('die Katze will','\U0001F62D'))),420,T(5),T(8)),(CTA,640,T(8),None)]
if K=='3':
    D.CH=44.58; b=.3937; DROP=3.7666; name='3_Book'; T=lambda n:DROP+n*b
    segs=[(src,.25,4.0166,DROP),(src,4.72,7.10,6*b),(src,7.98,9.95,5*b),(src,10.60,13.95,8*b)]
    txt=[(t(E(('Every night at 9:47.',None),('Watch the book','\U0001F4D6')),E(('Jeden Abend um 21:47.',None),('Achte auf das Buch','\U0001F4D6'))),1360,0,DROP),
         (t(E(('So I got her',None),('this pillow','\U0001F6CF\uFE0F')),E(('Also hab ich ihr',None),('dieses Kissen geholt','\U0001F6CF\uFE0F'))),420,DROP,T(6)),
         (t(E(("She hasn't moved",None),('since','\U0001F60C')),E(('Jetzt will sie nicht',None),('mehr aufstehen','\U0001F60C'))),1360,T(6),T(11)),(CTA,1360,T(11),None)]
print(name,'reveal',round(DROP,2),'CTA at',round(txt[4 if K!='3' else 3][2]/sum(s[3] for s in segs),2))
D.render(dict(segs=segs,txt=txt),name,DROP,duck=.4,out=f"{W}/out/BACKNEST_{'DE' if DE else 'EN'}",flash=True)
