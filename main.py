import json,os,sys,urllib.request as R
l=os.environ.get('MAKEFUN_ENV_URL')or sys.exit(1)
n='abcdefgh'
o=((1,-1),(1,1),(-1,-1),(-1,1))
u=[[-1]*4 for _ in range(32)];v=[[None]*4 for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d in range(4):
  a,b=o[d];r2=r+a;f2=f+b
  if 0<=r2<8 and 0<=f2<8 and (r2+f2)%2==0:
   u[i][d]=r2*4+(f2//2 if r2%2==0 else (f2-1)//2)
   r3=r+2*a;f3=f+2*b
   if 0<=r3<8 and 0<=f3<8 and (r3+f3)%2==0:v[i][d]=(r3*4+(f3//2 if r3%2==0 else (f3-1)//2),u[i][d])
def w(i):r=i//4;return n[(i%4)*2+r%2]+str(r+1)
def y(s):f=ord(s[0])-97;r=int(s[1])-1;return r*4+(f//2 if r%2==0 else (f-1)//2)
def B(p):return (0,1)if p==1 else (2,3)if p==3 else (0,1,2,3)
def C(b,s,p,ph,M,ds,sd):
 x=0
 for d in ds:
  t=v[s][d]
  if t:
   k,m=t;q=b[m]
   if q and (q-1)//2!=sd and not b[k]:
    x=1;c=b[:];c[m]=0;c[s]=0;r=k//4
    if (p==1 and r==7) or (p==3 and r==0):c[k]=p+1;M.append(ph+[k])
    else:c[k]=p;C(c,k,p,ph+[k],M,ds,sd)
 if not x and len(ph)>1:M.append(ph)
def E(b,sd):
 M=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:C(b,i,p,[i],M,B(p),sd)
 if M:return M,1
 Q=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==sd:
   for d in B(p):
    j=u[i][d]
    if j>=0 and not b[j]:Q.append([i,j])
 return Q,0
def G(b,ph):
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
H=(0,3,6,10,15,21,28,36)
I=[max(0,6-int(abs((i%4)*2+i//4%2-3.5)+abs(i//4-3.5)))for i in range(32)]
def L(b,sd):
 s=0
 for i,p in enumerate(b):
  r=i//4
  if p==1:s+=100+H[r]+(6 if r==0 else 0)
  elif p==2:s+=260+I[i]
  elif p==3:s-=100+H[7-r]+(6 if r==7 else 0)
  elif p==4:s-=260+I[i]
 return (s+8)*(1 if sd==0 else -1)
class M(Exception):pass
O=[0];P=12000;V={};Y=1e9;K=[0]*1024
def Z(b,sd,dp,al,be,pl):
 O[0]+=1
 if O[0]>P:raise M
 key=(tuple(b),sd)
 e=V.get(key);tt=None
 if e:
  d,sc,fl,tt=e
  if d>=dp:
   if fl==0:return sc
   if fl==1:al=max(al,sc)
   else:be=min(be,sc)
   if al>=be:return sc
 mv,cp=E(b,sd)
 if not mv:return -99999+pl
 if dp<=0 and not cp:return L(b,sd)
 def ok(m):
  if m==tt:return (0,0,0,0)
  if len(m)>1:
   a,z=m[0],m[1];ra=a//4;rb=z//4;rm=(ra+rb)//2
   fm=((a%4)*2+ra%2+(z%4)*2+rb%2)//2
   return (1,-len(m)*8-b[rm*4+(fm//2 if rm%2==0 else (fm-1)//2)],0,0)
  return (2,-((sd==0 and m[-1]//4==7) or (sd==1 and m[-1]//4==0)),0,-K[m[0]*32+m[-1]])
 mv.sort(key=ok)
 oa=al;best=mv[0]
 for i,m in enumerate(mv):
  c=G(b,m)
  if i==0:sc=-Z(c,1-sd,dp-1,-be,-al,pl+1)
  else:
   sc=-Z(c,1-sd,dp-1,-al-1,-al,pl+1)
   if al<sc<be:sc=-Z(c,1-sd,dp-1,-be,-al,pl+1)
  if sc>al:
   al=sc;best=m
   if al>=be:
    if len(m)==1:K[m[0]*32+m[-1]]+=1
    V[key]=(dp,al,1,best)
    return al
 V[key]=(dp,al,0 if al>oa else 2,best)
 return al
def aa(b,sd,lg):
 if len(lg)==1:return lg[0]
 O[0]=0;be=lg[0]
 for dp in range(1,13):
  try:
   lg.sort(key=lambda m:m!=be);al=-Y
   for m in lg:
    sc=-Z(G(b,m),1-sd,dp-1,-Y,-al,1)
    if sc>al:al=sc;be=m
  except M:break
  if al>99900 or O[0]>P:break
 return be
def ab(p,bo):
 q=R.Request(l+p,data=json.dumps(bo).encode(),headers={'content-type':'application/json'})
 try:
  with R.urlopen(q,timeout=9) as r:return json.load(r)
 except:return{'e':1}
def ac(s):return [{'b':1,'B':2,'w':3,'W':4}.get(c,0)for c in s[:32]]
def ad():
 while 1:
  g=ab('/game',{})
  if g.get('status')=='done':break
  if 'e' in g:break
  while g.get('status')=='your_move':
   ps=g['position'];lg=g['legal_moves'];sd=0 if ps.split()[1]=='b' else 1
   L2=[[y(mv[i:i+2])for i in range(0,len(mv),2)]for mv in lg]
   ch=aa(ac(ps),sd,L2);ok=0
   for mv in [ch]+[m for m in L2 if m!=ch]:
    h=ab('/move',{'game':g['game'],'move':''.join(w(i)for i in mv)})
    if 'e' not in h:g=h;ok=1;break
   if not ok:g=ab('/resign',{'game':g['game']})
  print('game',g.get('game'),g.get('outcome'),g.get('reason'),file=sys.stderr)
 print('done',g.get('wins'),g.get('draws'),g.get('losses'),file=sys.stderr)
if __name__=='__main__':ad()
