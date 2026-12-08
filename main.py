import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh";XY=[((i%4)*2+i//4%2,i//4) for i in range(32)]
ID={v:i for i,v in enumerate(XY)}
NB=[[(ID.get((x+dx,y+dy),-1),ID.get((x+2*dx,y+2*dy),-1)) for dx,dy in ((-1,1),(1,1),(-1,-1),(1,-1))] for x,y in XY]
TT={};N=[0];CAP=12000;KL={};HI={}
class A(Exception):pass
def J(b,i,p,s,path,cap):
 o=[]
 for d in range(4) if abs(p)==2 else (0,1) if s==1 else (2,3):
  m,l=NB[i][d]
  if m>=0 and l>=0 and b[m]*s<0 and b[l]==0:
   n=b[:];n[m]=0;n[i]=0;c=(p==1 and l>=28) or (p==-1 and l<4);n[l]=2*s if c else p;q=path+[l]
   if c:o.append((tuple(q),tuple(cap+[m])))
   else:
    r=J(n,l,n[l],s,q,cap+[m]);o.extend(r if r else [(tuple(q),tuple(cap+[m]))])
 return o
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:
   ds=range(4) if abs(p)==2 else (0,1) if s==1 else (2,3)
   for d in ds:
    m,l=NB[i][d]
    if m>=0 and b[m]*s<0 and l>=0 and b[l]==0:
     c.extend(J(b,i,p,s,[i],[]));break
 if c:return c
 o=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in range(4) if abs(p)==2 else (0,1) if s==1 else (2,3):
    m,_=NB[i][d]
    if m>=0 and b[m]==0:o.append(((i,m),()))
 return o
def P(b,mv,s):
 n=b[:];p=n[mv[0][0]];n[mv[0][0]]=0
 for c in mv[1]:n[c]=0
 n[mv[0][-1]]=2*s if p==s and ((s==1 and mv[0][-1]>=28) or (s==-1 and mv[0][-1]<4)) else p
 return n
def V(b,s):
 t=0;n=0
 for i,p in enumerate(b):
  if p==1:t+=100+(i//4)*6+(3 if i%4 in (1,2) else 0)+(8 if i<4 else 0)+(10 if i>=24 else 0);n+=1
  elif p==2:t+=185+(4-abs(i%4-1.5)-abs(i//4-3.5))*2;n+=1
  elif p==-1:t-=100+(7-i//4)*6+(3 if i%4 in (1,2) else 0)+(8 if i>=28 else 0)+(10 if i<8 else 0);n+=1
  elif p==-2:t-=185+(4-abs(i%4-1.5)-abs(i//4-3.5))*2;n+=1
 if n<=10:t=int(t*1.25)
 return t*s
def Q(b,s,a,be,d):
 v=V(b,s)
 if v>=be:return v
 if v>a:a=v
 if d>=8:return a
 ms=G(b,s)
 if not ms:return -10000
 for mv in ms:
  if not mv[1]:return a
  v=-Q(P(b,mv,s),-s,-be,-a,d+1)
  if v>a:a=v
  if a>=be:return a
 return a
def S(b,s,d,a,be):
 N[0]+=1
 if N[0]>CAP:raise A
 k=(tuple(b),s,d);h=TT.get(k)
 if h and h[0]>=d:
  v,f=h[1],h[2]
  if f==0:return v
  if f==1 and v>a:a=v
  elif f==2 and v<be:be=v
  if a>=be:return v
 if d==0:return Q(b,s,a,be,0)
 ms=G(b,s)
 if not ms:return -10000-d
 best=-10**9;bm=ms[0];ao=a;kl=KL.get(d,[])
 ms.sort(key=lambda m:(m!=h[3] if h else 0,m not in kl,-len(m[1]),-HI.get(m[0],0),not ((m[0][-1]>=28) if s==1 else (m[0][-1]<4))))
 for mv in ms:
  v=-S(P(b,mv,s),-s,d-1,-be,-a)
  if v>best:best,bm=v,mv
  if best>a:a=best
  if a>=be:
   if not mv[1]:
    KL[d]=[mv]+[x for x in kl if x!=mv][:1];HI[mv[0]]=HI.get(mv[0],0)+d*d
   break
 TT[k]=(d,best,1 if best>=be else 2 if best<=ao else 0,bm)
 return best
def parse(pos):
 f=pos.split();b=[0]*32
 for i,ch in enumerate(f[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b,1 if f[1]=="b" else -1
def nm(i):
 x,y=XY[i];return F[x]+str(y+1)
def choose(pos,legal):
 b,s=parse(pos)
 if len(legal)==1:return legal[0]
 ms=G(b,s);bn={"".join(nm(i) for i in mv[0]):mv for mv in ms}
 o=[bn[m] for m in legal if m in bn] or ms;best=o[0];N[0]=0
 for d in range(1,9):
  try:
   a,be=-10**9,10**9;cur=-10**9
   for mv in o:
    v=-S(P(b,mv,s),-s,d-1,-be,-a)
    if v>cur:cur,best=v,mv
    if cur>a:a=cur
   o.sort(key=lambda m:m!=best)
  except A:break
 return "".join(nm(i) for i in best[0])
def post(path,body):
 r=u.Request(E+path,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(f"{path}: {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
