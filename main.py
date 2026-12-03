import re,json,glob,os
p=glob.glob('/input/*.in')[0]
n,m,H,s=json.load(open(p,'rb')).values()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()and'I'!=w]
L=lambda s:{w for w in W(s.lower())if w[2:]}
r=n+', '+dict(happy='yay',sad='hug',tired='nap',anxious='calm',angry='vent',excited='hype',lonely='visit',bored='game')[m]+'! '+' '.join(sorted({x for h in H if'u'==h[0]and L(h[6:])&L(s)for x in N(h)}))
if[W(r.lower())]==[W(h.lower())[1:]for h in H if'c'==h[0]][-1:]:r+=' now'
os.makedirs('/output',exist_ok=1)
open('/output'+p[6:-2]+'out','w').write(json.dumps({'reply':r,'remember':N(s)}))
