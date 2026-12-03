import re,json,glob,os
n,m,H,s=json.load(open(p:=glob.glob('/input/*.in')[0],'rb')).values()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()>(w=='I')]
L=lambda s:{w for w in W(s.lower())if w[2:]}
r=' '.join([n,'happyglad sadhug tiredrest anxiouscalm angryvent excitedhype lonelyalone boredgame'.split(m)[1].split()[0],*sorted({x for h in H if h>'d'and L(h[6:])&L(s)for x in N(h)})])
if[W(r.lower())]==[W(h.lower())[1:]for h in H if h<'d'][-1:]:r+=' now'
os.makedirs('/output',exist_ok=1)
open('/output'+p[6:-2]+'out','w').write(json.dumps(dict(reply=r,remember=N(s))))
