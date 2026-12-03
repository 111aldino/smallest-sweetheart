import json,os,re
W=re.compile(r'[^\W_]+').findall
N=lambda s:[w for w in W(s)if w[0].isupper()and w!='I']
Q=lambda s:[w.lower()for w in W(s)]
I,O=[os.getenv('MAKEFUN_'+s+'_DIR','/'+s.lower())for s in('INPUT','OUTPUT')]
os.makedirs(O,exist_ok=1)
for f in os.listdir(I):
 if f[-3:]=='.in':
  n,d,H,m=json.loads(open(I+'/'+f,'rb').read()).values()
  S={w.lower()for w in W(m)if len(w)>2};R=[];L=''
  for h in H:
   if h[0]=='u':
    if any(len(w)>2 and w.lower()in S for w in W(h[6:])):R+=N(h[6:])
   else:L=h[11:]
  r=' '.join([n,{'hy':'yay','sd':'hug','td':'nap','as':'safe','ay':'vent','ed':'hype','ly':'visit','bd':'game'}[d[0]+d[-1]],*dict.fromkeys(R)])
  if Q(r)==Q(L):r+=' oh'
  E=[];a=''
  for x in dict.fromkeys(N(m)):
   if a and len(a)+len(x)>98:E+=a,;a=''
   a+=x+' '
  if a:E+=a,
  open(O+'/'+f[:-3]+'.out','wb').write(json.dumps({'reply':r,'remember':E}).encode()+b'\n')
