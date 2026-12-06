import json,os,re
E=os.environ.get
W=lambda s:re.findall(r'[^\W_]+',s)
N=lambda w:w!='I'and w[0].isupper()
M={'happy':'yay','sad':'hug','tired':'rest','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
i=E('MAKEFUN_INPUT_DIR','/input');o=E('MAKEFUN_OUTPUT_DIR','/output')
f=[x for x in os.listdir(i)if x.endswith('.in')][0]
c=json.load(open(i+'/'+f))
n,m,h,s=c['name'],c['mood'],c['history'],c['message']
w={x.lower()for x in W(s)if len(x)>2}
u=[x[6:]for x in h if x[:6]=='user: ']
p=[x[11:]for x in h if x[:11]=='companion: ']
r=[]
for l in u:
 if any(len(x)>2 and x.lower()in w for x in W(l)):
  for x in W(l):
   if N(x)and x not in r:r.append(x)
t=f"Oh {n}, {M[m]}!"
if r:t+=' I remember '+' and '.join(r)+'.'
t+=' I kept a note of it.'
if p and[w.lower()for w in W(t)]==[w.lower()for w in W(p[-1])]:t+=' Again.'
v=[]
for x in W(s):
 if N(x)and x not in v:v.append(x)
open(o+'/'+f[:-3]+'.out','w').write(json.dumps({'reply':t,'remember':v[:10]})+'\n')
