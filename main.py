import os,json,math
M=lambda a:sorted(a)[len(a)//2]

def K(a,g,r):
 v=sorted(x for _,x in a);d,k=max((v[i+1]/v[i],i+1)for i in range(len(v)-1))
 if d>g and v[k-1]<r*M(v[k:]):
  lo=[p for p in a if p[1]<=v[k-1]];hi=[p for p in a if p[1]>v[k-1]]
  if lo[-1][0]<hi[0][0]and hi[-1][0]-hi[0][0]>=14 and v[k-1]>=.08*M(v[k:]):return a
  if len(hi)>14 or r<.3:return hi
 return a
def C(t,v):
 a=K(K(list(zip(t,v)),2.2,.2),1.45,.55)
 if len(a)<15 or a[-1][0]-a[0][0]<14:return'insufficient_data',None
 for k in range(2,6):
  T=[x for _,x in a[-k:]];P=a[:-k];b=M([x for _,x in P[-40:]])
  if M(T)>1.55*b and min(T)>1.3*b and P[-1][1]<1.25*b and a[-1][0]-(P[-1][0]+a[-k][0])/2<7:return'insufficient_data',None
 t0=a[0][0];w=(a[-1][0]-t0)/45;B=[[]for _ in range(45)]
 for x,y in a:B[min(44,int((x-t0)/w))].append((x,math.log(y)))
 Y=[sorted(y for _,y in b)[int(.7*len(b))]for b in B if b];Z=[b[0][0]for b in B if b]
 m=len(Y);E=M(Y[:6]);L=M(Y[-6:]);R=[M(Y[i:i+3])for i in range(m-2)];P=max(R);pi=R.index(P)
 late=M(Y[-3:])-M(Y[-8:-5])if m>7 else 0
 if P-E>.37 and L-E<.35 and P-L>.25 and pi<m-5:
  j=pi+1
  while j and Y[j-1]>E+.22:j-=1
  return'spike_recovery',Z[j]-w/2
 if L-E<.11:return'no_change',None
 lab,thr=('sustained_rise',E+.18)if late>.07 else('step_stable',E+max(.07,.35*(L-E)))
 j=m-1
 while j and Y[j-1]>thr-.03:j-=1
 return lab,Z[j]-w/2+(2 if lab[1]=='u'else 0)
E=os.getenv;I=E('MAKEFUN_INPUT_DIR','/input');O=E('MAKEFUN_OUTPUT_DIR','/output')
for f in os.listdir(I):
 if f.endswith('.in'):
  d=json.load(open(I+'/'+f));L,N=C(d['timestamps'],d['values'])
  if N is not None:N=max(d['timestamps'][0],min(d['timestamps'][-1],N))
  os.makedirs(O,exist_ok=1);open(O+'/'+f[:-3]+'.out','w').write(json.dumps({'label':L,'onset_time':N}))
