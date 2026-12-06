import json,os,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def post(p,b):
 q=U.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with U.urlopen(q) as r:return json.load(r)
FL="abcdefgh"
def nm(i):
 r=i>>2;return FL[(i&3)*2+(r&1)]+str(r+1)
def ix(f,r):
 return r*4+(f>>1)if 0<=f<8 and 0<=r<8 else -1
def caps(b,i,path,out):
 p=b[i];f=(i&3)*2+((i>>2)&1);r=i>>2;fd=0
 ds=(1,)if p==1 else(-1,)if p==3 else(1,-1)
 for dr in ds:
  for df in(-1,1):
   m=ix(f+df,r+dr);l=ix(f+2*df,r+2*dr)
   if m<0 or l<0:continue
   q=b[m]
   if q and(q<3)!=(p<3)and not b[l]:
    fd=1;bb=b[:];bb[i]=0;bb[m]=0;hv=175 if q%2==0 else 100
    if(p==1 and l>27)or(p==3 and l<4):bb[l]=p+1;out.append((path+[l],bb,hv,1))
    else:
     bb[l]=p;n=len(out);caps(bb,l,path+[l],out)
     if len(out)==n:out.append((path+[l],bb,hv,1))
     else:
      for k in range(n,len(out)):out[k]=(out[k][0],out[k][1],out[k][2]+hv,1)
 return fd
def gen(b,s):
 out=[]
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):caps(b,i,[i],out)
 if out:return out
 for i,p in enumerate(b):
  if p and(p<3)==(s>0):
   f=(i&3)*2+((i>>2)&1);r=i>>2
   ds=(1,)if p==1 else(-1,)if p==3 else(1,-1)
   for dr in ds:
    for df in(-1,1):
     l=ix(f+df,r+dr)
     if l>=0 and not b[l]:
      bb=b[:];bb[i]=0;pr=(p==1 and l>27)or(p==3 and l<4);bb[l]=p+1 if pr else p
      out.append(([i,l],bb,60 if pr else 0,0))
 return out
AD=[0,3,6,11,18,28,42,0]
def ev(b):
 s=0;mt=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i>>2;f=(i&3)*2+(r&1);c=(6-abs(2*f-7))//2;g=(6-abs(2*f-7))+(6-abs(2*r-7))
  if p==1:v=100+AD[r]+c+(7 if r<1 else 0);mt+=100;s+=v
  elif p==2:v=175+g;mt+=175;s+=v
  elif p==3:v=100+AD[7-r]+c+(7 if r>6 else 0);mt-=100;s-=v
  else:v=175+g;mt-=175;s-=v
 return s+mt*(24-n)//32
INF=10**7;N=[0];BUD=13500;TT={}
class TO(Exception):pass
def ab(b,s,d,a,be,nc,ply):
 if nc>=40:return 0
 N[0]+=1
 if N[0]>BUD:raise TO
 mv=gen(b,s)
 if not mv:return-100000+ply
 cap=mv[0][3]
 if d<=0 and not cap:return ev(b)*s
 key=None
 if d>0:
  key=(bytes(b),s,nc if nc>23 else 0);e=TT.get(key);tm=None
  if e:
   if e[0]>=d:
    if e[2]==0:return e[1]
    if e[2]==1:a=max(a,e[1])
    else:be=min(be,e[1])
    if a>=be:return e[1]
   tm=e[3]
  mv.sort(key=lambda m:(m[0]==tm,m[2]),reverse=True)
 best=-INF;bp=None;a0=a
 for path,bb,h,cp in mv:
  v=-ab(bb,-s,d-1,-be,-a,0 if cp else nc+1,ply+1)
  if v>best:best=v;bp=path
  if v>a:a=v
  if a>=be:break
 if key:TT[key]=(d,best,2 if best<=a0 else 1 if best>=be else 0,bp)
 return best
def choose(pos,legal):
 f=pos.split();b=[{".":0,"b":1,"B":2,"w":3,"W":4}[c]for c in f[0]]
 s=1 if f[1]=="b"else-1;nc=int(f[2]);mv=gen(b,s)
 if len(mv)==1:t="".join(nm(i)for i in mv[0][0]);return t if t in legal else legal[0]
 if len(TT)>200000:TT.clear()
 N[0]=0;best=mv[0][0];d=1;sc={}
 try:
  while d<=24:
   a=-INF;cb=None
   for path,bb,h,cp in sorted(mv,key=lambda m:sc.get(tuple(m[0]),m[2]),reverse=True):
    v=-ab(bb,-s,d-1,-INF,-a,0 if cp else nc+1,1);sc[tuple(path)]=v
    if v>a:a=v;cb=path
   best=cb;d+=1
   if N[0]>=BUD:break
 except TO:pass
 t="".join(nm(i)for i in best)
 return t if t in legal else legal[0]
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
