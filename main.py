import os,json
from http.client import HTTPConnection as C
S=[-1]*128
for i in range(128):
 q,d=i>>2,i&3;r=q>>2;f=(q&3)*2|r&1;a=r+[1,1,-1,-1][d];b=f+[-1,1,-1,1][d]
 if 0<=a<8 and 0<=b<8:S[i]=a*4+b//2
MN=[0]*32;KG=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2|r&1;MN[q]=[0,0,2,4,7,11,16,0][r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0);KG[q]=3*(min(f,7-f)+min(r,7-r))-6
KV=130;TT={};KL=[[0,0] for _ in range(128)];HI=[0]*2048;ND=[0]
class A(Exception):pass
def jp(a,q,k,y,z,g,M,P,f,w):
 n=0;d=0 if k else f;e=3 if k else f+1
 while d<=e:
  h=S[q*4+d];l=S[h*4+d] if h>=0 else -1
  if l>=0 and not y>>l&1:
   if z>>h&1:
    n=1;v=g|1<<h
    if not k and w>>l&1:M.append(a|l<<5|1024);P.append(v)
    else:jp(a,l,k,y&~(1<<h),z&~(1<<h),v,M,P,f,w)
  d+=1
 if not n and g:M.append(a|q<<5);P.append(g)
def gn(B,W,K,s,o=0):
 u=(B,W)[s];t=(W,B)[s];c=B|W;w=15<<28 if s==0 else 15;f=2*s;M=[];P=[];Q=[];y=u
 while y:
  x=y&-y;y^=x;Q.append(x.bit_length()-1)
 for q in Q:jp(q,q,K>>q&1,c&~(1<<q),t,0,M,P,f,w)
 if M or o:return M,P
 for q in Q:
  k=K>>q&1;d=0 if k else f;e=3 if k else f+1
  while d<=e:
   z=S[q*4+d]
   if z>=0 and not c>>z&1:M.append(q|z<<5|(1024 if not k and w>>z&1 else 0));P.append(0)
   d+=1
 return M,P
def ev(B,W,K,s):
 a=b=0;n=0
 for m,g in((B,1),(W,-1)):
  while m:
   x=m&-m;q=x.bit_length()-1;m^=x;n+=1
   if K>>q&1:a+=g*(KV+KG[q if g>0 else 31-q]);b+=g*KV
   else:a+=g*(100+MN[q if g>0 else 31-q]);b+=g*100
 a+=b*(24-n)//96
 return a*(1-2*s)
def mv(B,W,K,s,m,p):
 f=m&31;t=m>>5&31;K&=~p;u=(B,W)[s];v=(W,B)[s]
 v&=~p;u&=~(1<<f)
 if K>>f&1:K&=~(1<<f);K|=1<<t
 elif m>>10&1:K|=1<<t
 u|=1<<t
 return ((u,v,K),(v,u,K))[s]
def sr(B,W,K,s,d,a,b,p):
 ND[0]+=1
 if ND[0]>16000:raise A
 k=B|W<<32|K<<64|s<<96;e=TT.get(k);g=0
 if e and e[0]>=d:
  v=e[1]
  if v>90000:v-=p
  elif v<-90000:v+=p
  if e[2]==1:return v,e[3],e[4]
  if e[2]==2 and v>=b:return v,0,0
  if e[2]==3 and v<=a:return v,0,0
  g=e[3]
 M,P=gn(B,W,K,s,d<=0)
 if d<=0:
  v=ev(B,W,K,s)
  if v>=b:return v,0,0
  if v>a:a=v
  if not M:return v,0,0
 elif not M:return -99999+p,0,0
 L=[]
 for i,m in enumerate(M):
  v=0
  if m==g:v=1<<28
  else:
   c=P[i]
   while c:
    x=c&-c;q=x.bit_length()-1;c^=x;v+=KV if K>>q&1 else 100
   if m>>10&1:v+=64
   if m==KL[p][0]:v+=1<<20
   elif m==KL[p][1]:v+=1<<19
   v+=HI[s*1024+(m&31)*32+(m>>5&31)]
  L.append((-v,i))
 L.sort();bs=-10**9;bm=0;bc=0;a0=a
 for _,i in L:
  m=M[i];c=P[i];B2,W2,K2=mv(B,W,K,s,m,c);v,_,_=sr(B2,W2,K2,s^1,d-1,-b,-a,p+1);v=-v
  if v>bs:bs=v;bm=m;bc=c
  if v>a:
   a=v
   if a>=b:
    if not c:
     KL[p][1]=KL[p][0];KL[p][0]=m;HI[s*1024+(m&31)*32+(m>>5&31)]+=d*d
    break
 TT[k]=(d,3 if bs<=a0 else 2 if bs>=b else 1,bs+(p if bs>90000 else -p if bs<-90000 else 0),bm,bc)
 return bs,bm,bc
def bm(B,W,K,s):
 M,P=gn(B,W,K,s)
 if len(M)==1:return M[0],P[0]
 ND[0]=0;b=M[0];c=P[0]
 if len(TT)>300000:TT.clear()
 for d in range(1,11):
  try:v,b,c=sr(B,W,K,s,d,-10**9,10**9,0)
  except A:break
 return b,c
def pt(lm,m,c):
 f=m&31;t=m>>5&31
 for v in lm:
  q=[(ord(v[i+1])-49)*4+(ord(v[i])-97)//2 for i in range(0,len(v),2)]
  if q[0]!=f or q[-1]!=t:continue
  g=0
  for i in range(len(q)-1):
   a=q[i];b=q[i+1]
   if abs(a//4-b//4)==2:g|=1<<((a//4+b//4)//2*4+(((a&3)*2+(a>>2&1)+(b&3)*2+(b>>2&1))//2)//2)
  if g==c:return v
 return lm[0]
u=os.environ['MAKEFUN_ENV_URL'][7:].split(':');h=C(u[0],int(u[1]))
def ps(a,o):
 global h
 for _ in range(3):
  try:
   h.request('POST',a,json.dumps(o));r=h.getresponse();return json.loads(r.read())
  except Exception:h=C(u[0],int(u[1]))
 return {}
g=ps('/game',{})
while g and g.get('status')!='done':
 if g.get('status')=='your_move':
  lm=g['legal_moves']
  if len(lm)==1:v=lm[0]
  else:
   z=g['position'].split();s0=z[0]
   B=sum(1<<q for q,ch in enumerate(s0) if ch in 'bB');W=sum(1<<q for q,ch in enumerate(s0) if ch in 'wW');K=sum(1<<q for q,ch in enumerate(s0) if ch in 'BW')
   sd=0 if z[1]=='b' else 1;m,c=bm(B,W,K,sd);v=pt(lm,m,c)
  g=ps('/move',{'game':g['game'],'move':v})
 else:g=ps('/game',{})
