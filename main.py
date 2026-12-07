import json,os,sys,urllib.request as R,urllib.error as E
U=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
F='abcdefgh'
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[[-1]*4 for _ in range(32)];J=[[None]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d in range(4):
  a,b=D[d];r2=r+a;f2=f+b
  if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
   S[i][d]=r2*4+(f2//2 if r2%2==0 else (f2-1)//2)
   r3=r+2*a;f3=f+2*b
   if 0<=r3<8 and 0<=f3<8 and (r3+f3)%2==0:J[i][d]=(r3*4+(f3//2 if r3%2==0 else (f3-1)//2),S[i][d])
def N(i):
 r=i//4;return F[(i%4)*2+r%2]+str(r+1)
def X(s):
 f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f//2 if r%2==0 else (f-1)//2)
def DS(p):return (0,1)if p==1 else (2,3)if p==3 else (0,1,2,3)
def CP(b,s,p,ph,A,D,sd):
 x=0
 for d in D:
  t=J[s][d]
  if t:
   k,m=t;q=b[m]
   if q and (q-1)//2!=sd and not b[k]:
    x=1;c=b[:];c[m]=0;c[s]=0;r=k//4
    if p==1 and r==7 or p==3 and r==0:c[k]=p+1;A.append(ph+[k])
    else:c[k]=p;CP(c,k,p,ph+[k],A,D,sd)
 if not x and len(ph)>1:A.append(ph)
def GN(b,sd):
 A=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:CP(b,i,p,[i],A,DS(p),sd)
 if A:return A,1
 Q=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:
   for d in DS(p):
    j=S[i][d]
    if j>=0 and not b[j]:Q.append([i,j])
 return Q,0
def AP(b,ph):
 c=b[:];p=c[ph[0]];c[ph[0]]=0
 for a,z in zip(ph,ph[1:]):
  ra=a//4;rb=z//4
  if abs(rb-ra)==2:
   rm=(ra+rb)//2;fm=((a%4)*2+ra%2+(z%4)*2+rb%2)//2;c[rm*4+(fm//2 if rm%2==0 else (fm-1)//2)]=0
 r=ph[-1]//4
 if p==1 and r==7:c[ph[-1]]=2
 elif p==3 and r==0:c[ph[-1]]=4
 else:c[ph[-1]]=p
 return c
PM=(0,3,6,10,15,21,28,36)
KG=[max(0,6-int(abs((i%4)*2+i//4%2-3.5)+abs(i//4-3.5)))for i in range(32)]
def EV(b):
 s=0
 for i,p in enumerate(b):
  if p==1:s+=100+PM[i//4]+(4 if i<4 else 0)
  elif p==2:s+=175+KG[i]
  elif p==3:s-=100+PM[7-i//4]+(4 if i>27 else 0)
  elif p==4:s-=175+KG[i]
 return s
class A(Exception):pass
ND=[0];BD=12000
def SR(b,sd,dp,al,be,pl):
 ND[0]+=1
 if ND[0]>BD:raise A
 mv,cp=GN(b,sd)
 if not mv:return -99999+pl
 if dp<=0 and not cp:return EV(b) if sd==0 else -EV(b)
 mv.sort(key=lambda m:(-len(m),-(1 if sd==0 and m[-1]//4==7 or sd==1 and m[-1]//4==0 else 0)))
 for m in mv:
  sc=-SR(AP(b,m),1-sd,dp-1,-be,-al,pl+1)
  if sc>=be:return be
  if sc>al:al=sc
 return al
def CH(b,sd,lg):
 if len(lg)==1:return lg[0]
 ND[0]=0;be=lg[0]
 for dp in range(1,9):
  try:
   lg.sort(key=lambda m:0 if m==be else 1);al=-10**9
   for m in lg:
    sc=-SR(AP(b,m),1-sd,dp-1,-10**9,-al,1)
    if sc>al:al=sc;be=m
  except A:break
  if al>99900 or ND[0]>BD:break
 return be
def PO(p,bo):
 q=R.Request(U+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(q,timeout=9) as r:return json.load(r)
 except E.HTTPError as x:return {'e':x.code}
 except Exception:return {'e':1}
def PS(s):
 return [{'b':1,'B':2,'w':3,'W':4}.get(c,0)for c in s[:32]]
def MN():
 while 1:
  g=PO('/game',{})
  if g.get('status')=='done':break
  if 'e' in g:break
  while g.get('status')=='your_move':
   ps=g['position'];lg=g['legal_moves'];sd=0 if ps.split()[1]=='b' else 1
   L2=[[X(mv[i:i+2])for i in range(0,len(mv),2)]for mv in lg]
   ch=CH(PS(ps),sd,L2);ok=0
   for mv in [ch]+[m for m in L2 if m!=ch]:
    h=PO('/move',{'game':g['game'],'move':''.join(N(i)for i in mv)})
    if 'e' not in h:g=h;ok=1;break
   if not ok:g=PO('/resign',{'game':g['game']})
  print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
 print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
if __name__=='__main__':MN()
