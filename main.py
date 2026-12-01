import json,os,urllib.request as U
E=os.environ.get("MAKEFUN_ENV_URL") or exit(1)
F="abcdefgh"
NM=[F[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
SI={n:i for i,n in enumerate(NM)}
def ix(f,r):return r*4+(f-r%2)//2 if 0<=f<8 and 0<=r<8 else-1
NB=[];MI={}
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;NB.append(tuple((ix(f+d,r+e),ix(f+2*d,r+2*e)) for d,e in((-1,1),(1,1),(-1,-1),(1,-1))))
 for a,b in NB[i]:
  if b>=0:MI[(i,b)]=a
def jmp(b,i,p,s,path,taken,out,ds,vl=0):
 moved=False
 for d in ds:
  st,la=NB[i][d]
  if la>=0 and b[st]*s<0 and not b[la]:
   m=b[st];v=175 if m*m==4 else 100;b[i]=0;b[st]=0;b[la]=p
   if p*p==1 and la//4==(7 if s>0 else 0):out.append((path+(la,),taken+(st,),vl+v))
   else:jmp(b,la,p,s,path+(la,),taken+(st,),out,ds,vl+v)
   b[i]=p;b[st]=m;b[la]=0;moved=True
 if not moved and len(path)>1:out.append((path,taken,vl))
def gen(b,s):
 caps=[];qui=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  ds=(0,1,2,3) if p*p==4 else((0,1) if s>0 else(2,3))
  n=len(caps);jmp(b,i,p,s,(i,),(),caps,ds)
  if len(caps)==n:
   for d in ds:
    st=NB[i][d][0]
    if st>=0 and not b[st]:qui.append(((i,st),(),0))
 return caps or qui
def ap(b,m):
 c=b[:];p=c[m[0][0]];c[m[0][0]]=0
 for t in m[1]:c[t]=0
 l=m[0][-1]
 c[l]=p*2 if p*p==1 and l//4==(7 if p>0 else 0) else p
 return c
def ev(b):
 t=0;ma=0;np=0
 for i,p in enumerate(b):
  if p:
   np+=1;r=i//4;f=(i%4)*2+r%2;w=1 if p>0 else-1
   if p*p==1:
    a=r if p>0 else 7-r;v=100+(0,0,2,5,9,14,20,0)[a]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(2 if f in(0,7) else 0)+(8 if a==0 and f in(2,6) else 4 if a==0 and f==4 else 0);ma+=w*100
   else:v=175+3*(min(f,7-f)+min(r,7-r))-6;ma+=w*175
   t+=w*v
 t+=ma*(24-np)//96
 return t
class X(Exception):pass
N=0;L=5500;T={};M=10000;K1=[0]*64;K2=[0]*64
def Q(b,s,a,be,pl):
 global N
 N+=1
 if N>L:raise X
 ms=gen(b,s)
 if not ms:return-M+pl
 cs=[m for m in ms if m[1]]
 if not cs:return ev(b)*s
 st=ev(b)*s
 if st>=be:return be
 if st>a:a=st
 for m in sorted(cs,key=lambda m:-m[2]):
  v=-Q(ap(b,m),-s,-be,-a,pl+1)
  if v>a:a=v
  if a>=be:break
 return a
def S(b,s,d,a,be,pl):
 global N
 N+=1
 if N>L:raise X
 ms=gen(b,s)
 if not ms:return-M+pl
 if d<=0:return Q(b,s,a,be,pl)
 k=(tuple(b),s);e=T.get(k);bm=None
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
  bm=e[3]
 ao=a
 ms.sort(key=lambda m:(0 if m==bm else 1 if m==K1[pl] or m==K2[pl] else 2,-m[2]))
 j=0
 for m in ms:
  j+=1
  v=-S(ap(b,m),-s,d-1,-be,-a,pl+1) if j<2 else -S(ap(b,m),-s,d-1,-a-1,-a,pl+1)
  if j>1 and a<v<be:v=-S(ap(b,m),-s,d-1,-be,-a,pl+1)
  if v>a:a=v;bm=m
  if a>=be:
   if not m[1] and m!=K1[pl]:K2[pl]=K1[pl];K1[pl]=m
   break
 if len(T)>150000:T.clear()
 T[k]=(d,a,0 if ao<a<be else 1 if a>=be else 2,bm)
 return a
def root(b,s,ms):
 global N
 if len(ms)==1:return ms[0]
 ms=sorted(ms,key=lambda m:-m[2]);bm=ms[0]
 for d in range(1,16):
  N=0
  try:
   a=-10**9;bb=ms[0]
   for m in ms:
    v=-S(ap(b,m),-s,d-1,-10**9,-a,1)
    if v>a:a=v;bb=m
   bm=bb
  except X:break
 return bm
def post(p,body):
 q=U.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q) as r:return json.load(r)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  D={".":0,"b":1,"B":2,"w":-1,"W":-2};b=[D[c] for c in g["position"].split()[0]]
  s=1 if g["colour"]=="black" else-1
  ms=[]
  for mv in g["legal_moves"]:
   pa=tuple(SI[mv[i:i+2]] for i in range(0,len(mv),2))
   ta=tuple(MI[(pa[j],pa[j+1])] for j in range(len(pa)-1) if abs(pa[j]//4-pa[j+1]//4)==2);ms.append((mv,pa,ta,sum(175 if abs(b[t])==2 else 100 for t in ta)))
  ch=root(b,s,[m[1:] for m in ms])
  mv=[m[0] for m in ms if m[1]==ch[0]][0]
  g=post("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']} lvl={g.get('level')}")
print(f"done: {g.get('wins')}W {g.get('draws')}D {g.get('losses')}L")
