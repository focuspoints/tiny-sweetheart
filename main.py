import re,json,glob
n,m,H,s=json.load(open(p:=glob.glob('/input/*')[0],'rb')).values()
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda s:[w for w in W(s)if w[0].isupper()>(w=='I')]
L=lambda s:{w.lower()for w in W(s)if w[2:]}
r=' '.join([n,'anxioussafe sadhug tiredrest boredquest angrysteam happyyay lonelyvisit excitedhype'.split(m)[1][:5]]+sorted({x for h in H if h>'d'and L(s)&L(h[6:])for x in N(h)}))
r+=' ok'*(W(r.lower())in[W(h.lower())[1:]for h in H if h<'d'][-1:])
open('/output'+p[6:-2]+'out','w').write(json.dumps({'reply':r,'remember':re.findall('.{1,99}(?= |$)',' '.join(N(s)))}))
