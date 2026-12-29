# page_src.html + page/* -> one self-contained file: backnest-malta.html
import base64,re,os
d=os.path.dirname(os.path.abspath(__file__));t=open(d+'/page_src.html',encoding='utf8').read()
mt={'jpg':'image/jpeg','svg':'image/svg+xml','woff2':'font/woff2'}
for f in set(re.findall(r'[\w-]+\.(?:jpg|svg|woff2)',t)):
    t=t.replace(f,'data:%s;base64,%s'%(mt[f.rsplit('.',1)[1]],base64.b64encode(open(d+'/page/'+f,'rb').read()).decode()))
open(d+'/backnest-malta.html','w',encoding='utf8').write(t)
