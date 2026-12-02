import json,os,urllib.request
N=[];J=[]
for i in range(32):
 r,c=i//4,(i%4)*2+(i//4)%2;n=[];j=[]
 for dr,dc in((1,1),(1,-1),(-1,1),(-1,-1)):
  a,b=r+dr,c+dc;a2,b2=r+2*dr,c+2*dc
  n.append(a*4+b//2 if 0<=a<8 and 0<=b<8 else -1)
  j.append(a2*4+b2//2 if 0<=a2<8 and 0<=b2<8 else -1)
 N.append(n);J.append(j)
MP=(4,6,6,4,6,8,8,6,8,10,10,8,12,14,14,12,18,20,20,18,26,28,28,26,38,40,40,38,0,0,0,0)
MR=[(7-i//4)*4+i%4 for i in range(32)]
V=(0,100,285,100,285)
TT={};KIL={};HIS={};ND=[0];LIM=30000
class A(Exception):pass
def ev(b):
 s=0;n=0
 for i in range(32):
  p=b[i]
  if p:
   n+=1
   if p==1:s+=100+MP[i]
   elif p==3:s-=100+MP[MR[i]]
   else:
    r=i//4;c=(i%4)*2+r%2;k=294-(abs(2*r-7)+abs(2*c-7))//2
    s+=k if p==2 else -k
 if n<16:s+=s*(16-n)//32
 return s
def jc(b,i,p,path,cap,out):
 f=0;ds=(0,1,2,3) if p%2==0 else (0,1) if p==1 else (2,3)
 for d in ds:
  m=N[i][d];l=J[i][d]
  if m>=0 and l>=0 and not b[l] and b[m] and (b[m]<3)!=(p<3):
   f=1;nb=b[:];nb[i]=0;nb[m]=0;nb[l]=p
   if p%2 and (l>=28 if p==1 else l<4):out.append((path+(l,),cap+(m,)))
   elif not jc(nb,l,p,path+(l,),cap+(m,),out):out.append((path+(l,),cap+(m,)))
 return f
def gen(b,s):
 cp=[]
 for i in range(32):
  p=b[i]
  if p and (p<3)==(s<1):jc(b,i,p,(i,),(),cp)
 if cp:return cp
 st=[]
 for i in range(32):
  p=b[i]
  if p and (p<3)==(s<1):
   ds=(0,1,2,3) if p%2==0 else (0,1) if p==1 else (2,3)
   for d in ds:
    l=N[i][d]
    if l>=0 and not b[l]:st.append(((i,l),()))
 return st
def do(b,mv):
 path,cap=mv;nb=b[:];p=nb[path[0]];nb[path[0]]=0
 for x in cap:nb[x]=0
 if p%2 and (path[-1]>=28 if p==1 else path[-1]<4):p+=1
 nb[path[-1]]=p;return nb
def qs(b,s,a,be,ply,nc):
 if nc>=40:return 0
 ND[0]+=1
 if ND[0]>LIM:raise A
 mv=gen(b,s)
 if not mv:return -99999+ply
 if not mv[0][1]:
  v=ev(b)
  if v>40:v-=(v-40)*nc//60
  elif v<-40:v+=(0-v-40)*nc//60
  return v if s<1 else -v
 mv.sort(key=lambda m:-sum(V[b[x]] for x in m[1]))
 best=-10**9
 for m in mv:
  v=-qs(do(b,m),1-s,-be,-a,ply+1,0)
  if v>best:best=v
  if v>a:a=v
  if a>=be:break
 return best
def neg(b,s,d,a,be,ply,nc):
 if nc>=40:return 0
 if d<=0:return qs(b,s,a,be,ply,nc)
 ND[0]+=1
 if ND[0]>LIM:raise A
 k=(bytes(b),s);e=TT.get(k);tm=None
 if e:
  tm=e[3]
  if e[0]>=d:
   if e[2]==0:return e[1]
   if e[2]==1:a=max(a,e[1])
   else:be=min(be,e[1])
   if a>=be:return e[1]
 mv=gen(b,s)
 if not mv:return -99999+ply
 def sc(m):
  if tm and m[0]==tm:return 10**7
  if m[1]:return 10**6+sum(V[b[x]] for x in m[1])
  if m[0] in KIL.get(ply,()):return 900000
  return HIS.get((s,m[0]),0)
 mv.sort(key=sc,reverse=True)
 best=-10**9;bm=None;aa=a
 for m in mv:
  v=-neg(do(b,m),1-s,d-1,-be,-a,ply+1,0 if m[1] else nc+1)
  if v>best:best=v;bm=m[0]
  if v>a:a=v
  if a>=be:
   if not m[1]:
    kl=KIL.setdefault(ply,[])
    if m[0] not in kl:kl.append(m[0]);del kl[:-2]
    HIS[(s,m[0])]=HIS.get((s,m[0]),0)+d*d
   break
 TT[k]=(d,best,2 if best<=aa else 1 if best>=be else 0,bm)
 return best
def pick(b,s,nc):
 mv=gen(b,s)
 if len(mv)<=1:return mv[0]
 if len(TT)>300000:TT.clear()
 KIL.clear();HIS.clear();ND[0]=0;bm=mv[0];d=1
 while d<40:
  try:
   a=-10**9;best=-10**9
   for m in sorted(mv,key=lambda m:m[0]!=bm[0]):
    v=-neg(do(b,m),1-s,d-1,-10**9,-a,1,0 if m[1] else nc+1)
    if v>best:best=v;bm=m
    if v>a:a=v
  except A:break
  d+=1
 return bm
def main():
 U=os.environ["MAKEFUN_ENV_URL"]
 def post(p,x):
  q=urllib.request.Request(U+p,data=json.dumps(x).encode(),headers={"content-type":"application/json"})
  return json.load(urllib.request.urlopen(q))
 NM=["abcdefgh"[(i%4)*2+(i//4)%2]+str(i//4+1) for i in range(32)]
 CM={".":0,"b":1,"B":2,"w":3,"W":4}
 while 1:
  g=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   f=g["position"].split();b=[CM[x] for x in f[0]];s=0 if f[1]=="b" else 1
   try:
    m=pick(b,s,int(f[2]));mv="".join(NM[i] for i in m[0])
    if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
   except Exception:mv=g["legal_moves"][0]
   g=post("/move",{"game":g["game"],"move":mv})
if __name__=="__main__":main()
