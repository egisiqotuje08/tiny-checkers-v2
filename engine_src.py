import json,os,sys,urllib.request as q
sys.setrecursionlimit(100000)
U=os.environ["MAKEFUN_ENV_URL"]
M=4294967295;E=252645135;O=4042322160;C=16843009;D=2155905152
def NE(x):return(((x&E)<<4)|((x&O&~D)<<5))&M
def NW(x):return(((x&E&~C)<<3)|((x&O)<<4))&M
def SE(x):return((x&E)>>4)|((x&O&~D)>>3)
def SW(x):return((x&E&~C)>>5)|((x&O)>>4)
SH=(NE,NW,SE,SW);IV=(3,2,1,0)
PM=(-12,16,16,12,4,20,20,-8,-6,7,0,2,-4,2,4,19,0,6,8,26,27,14,16,17,18,38,35,36,0,0,0,0)
PK=(-12,2,14,12,-10,18,9,14,8,-4,20,14,-8,4,-2,-8,-5,4,1,7,14,20,-4,14,14,18,3,14,3,14,-7,6)
def TB(p,b,m):
 T=[]
 for j in range(4):
  t=[0]*256
  for v in range(256):
   s=0
   for i in range(8):
    if v>>i&1:s+=b+(p[31-j*8-i] if m else p[j*8+i])
   t[v]=s
  T.append(t)
 return T
A=TB(PM,100,0);B2=TB(PM,100,1);C2=TB(PK,230,0);D2=TB(PK,230,1)
PS=[];PW=[]
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;m=w=0
 for t in range(32):
  r2=t//4;f2=(t%4)*2+r2%2
  if r2>r and abs(f2-f)<2:m|=1<<t
  if r2<r and abs(f2-f)<2:w|=1<<t
 PS.append(m);PW.append(w)
B=W=K=Y=Q=R=0
GB=b"1\x8d#o\x80\xa3\x95s)C\xa2\x03'\rK\x9a\x1f&\xa5[xEz[\x1fjX|\x02\x9d#\x1e\x15\x01\x11H\xa5>\"Y\x06\rk\x83\x7f\x16Zj~\x92";NB=b"46#SB2'S@5%\x00\x121\x13$3\x03\x11A\x015\x12\x12\x02"
TT={};H=[[0]*32 for _ in range(32)];KL=[[0,0] for _ in range(80)]
N=BG=0;AB=0;ST=[];SP=0;GM=1;PT=set()
def CF(s,g,e,o,c,f0,out):
 mv=0
 for d in ((0,1,2,3) if g else ((0,1) if Y==0 else (2,3))):
  sh=SH[d];mid=sh(1<<s)&e
  if not mid:continue
  land=sh(mid)&~o
  if not land:continue
  mv=1;ls=land.bit_length()-1
  if not g and (ls>27 if Y==0 else ls<4):out.append((f0,ls,c|mid,0))
  else:CF(ls,g,e^mid,o^mid^(1<<s)|land,c|mid,f0,out)
 if not mv and c:out.append((f0,s,c,0))
def CFP(s,g,e,o,c,p,out):
 mv=0
 for d in ((0,1,2,3) if g else ((0,1) if Y==0 else (2,3))):
  sh=SH[d];mid=sh(1<<s)&e
  if not mid:continue
  land=sh(mid)&~o
  if not land:continue
  mv=1;ls=land.bit_length()-1
  if not g and (ls>27 if Y==0 else ls<4):out.append((p[0],ls,c|mid,p+(ls,)))
  else:CFP(ls,g,e^mid,o^mid^(1<<s)|land,c|mid,p+(ls,),out)
 if not mv and c:out.append((p[0],s,c,p))
def G(rp=0):
 own,ene=(B,W) if Y==0 else (W,B)
 o=B|W;em=~o&M;mn=own&~K;kg=own&K;fw=(0,1) if Y==0 else (2,3);cs=0
 for d in fw:
  sh=SH[d];land=sh(sh(mn)&ene)&em
  if land:cs|=SH[IV[d]](SH[IV[d]](land)&ene)&mn
 for d in (0,1,2,3):
  sh=SH[d];land=sh(sh(kg)&ene)&em
  if land:cs|=SH[IV[d]](SH[IV[d]](land)&ene)&kg
 if cs:
  out=[];x=cs
  while x:
   b=x&-x;s=b.bit_length()-1;x^=b
   (CFP(s,K>>s&1,ene,o,0,(s,),out) if rp else CF(s,K>>s&1,ene,o,0,s,out))
  return out,1
 mv=[]
 for d in fw:
  t=SH[d](mn)&em
  while t:
   b=t&-t;s=b.bit_length()-1;t^=b
   f=SH[IV[d]](b)&mn;mv.append((f.bit_length()-1,s,0,(f.bit_length()-1,s) if rp else 0))
 for d in (0,1,2,3):
  t=SH[d](kg)&em
  while t:
   b=t&-t;s=b.bit_length()-1;t^=b
   f=SH[IV[d]](b)&kg;mv.append((f.bit_length()-1,s,0,(f.bit_length()-1,s) if rp else 0))
 return mv,0
def MK(m):
 global B,W,K,Y,Q
 ST.append((B,W,K,Y,Q));f,t,c,_=m;fb=1<<f;tb=1<<t
 if Y==0:B=B^fb|tb;W&=~c
 else:W=W^fb|tb;B&=~c
 if K>>f&1:K=K^fb|tb
 elif (t>27 if Y==0 else t<4):K|=tb
 K&=~c;Q=0 if c else Q+1;Y^=1
def UM():
 global B,W,K,Y,Q
 B,W,K,Y,Q=ST.pop()
EC={}
def EV():
 kk=(B,W,K,Y,Q);vv=EC.get(kk)
 if vv is not None:return vv
 vv=_E()
 if len(EC)>200000:EC.clear()
 EC[kk]=vv;return vv
def _E():
 bm=B&~K;wm=W&~K;bk=B&K;wk=W&K
 sc=(A[0][bm&255]+A[1][bm>>8&255]+A[2][bm>>16&255]+A[3][bm>>24&255]
 -B2[0][wm&255]-B2[1][wm>>8&255]-B2[2][wm>>16&255]-B2[3][wm>>24&255]
 +C2[0][bk&255]+C2[1][bk>>8&255]+C2[2][bk>>16&255]+C2[3][bk>>24&255]
 -D2[0][wk&255]-D2[1][wk>>8&255]-D2[2][wk>>16&255]-D2[3][wk>>24&255])
 em=~(B|W)&M
 bkm=(NE(bk)|NW(bk)|SE(bk)|SW(bk))&em;wkm=(NE(wk)|NW(wk)|SE(wk)|SW(wk))&em
 sc+=3*(((NE(bm)|NW(bm))&em).bit_count()+bkm.bit_count()-((SE(wm)|SW(wm))&em).bit_count()-wkm.bit_count())+8*((bm&13).bit_count()-(wm&0xB0000000).bit_count())
 if bk and not bkm:sc-=35
 if wk and not wkm:sc+=35
 x=bm
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b
  if s>15 and not PS[s]&wm:
   r=s//4-3;sc+=r*10+2*r*r;e=wk;d=6
   while e:
    b2=e&-e;t2=b2.bit_length()-1;e^=b2;d=min(d,abs(s//4-t2//4)+abs((s%4)*2+s//4%2-((t2%4)*2+t2//4%2)))
   sc+=d
 x=wm
 while x:
  b=x&-x;s=b.bit_length()-1;x^=b
  if s<16 and not PW[s]&bm:
   r=(31-s)//4-3;sc-=r*10+2*r*r;e=bk;d=6
   while e:
    b2=e&-e;t2=b2.bit_length()-1;e^=b2;d=min(d,abs(s//4-t2//4)+abs((s%4)*2+s//4%2-((t2%4)*2+t2//4%2)))
   sc-=d
 mat=100*(bm.bit_count()-wm.bit_count())+200*(bk.bit_count()-wk.bit_count())
 pc=(B|W).bit_count()
 sc+=mat*(24-pc)//120
 if mat>100:sc-=Q*(4+Q//4)
 elif mat<-100:sc+=Q*(4+Q//4)
 if pc<15 and mat:
  def DS(ks,es):
   t=0
   while ks:
    b=ks&-ks;s=b.bit_length()-1;ks^=b
    r1=s//4;f1=(s%4)*2+r1%2;bst=99;e=es
    while e:
     b2=e&-e;tt=b2.bit_length()-1;e^=b2
     d=abs(r1-tt//4)+abs(f1-((tt%4)*2+tt//4%2))
     if d<bst:bst=d
    t+=bst
   return t
  sc+=8*((bk&417792).bit_count()-(wk&417792).bit_count())
  if bk.bit_count()==1 and wk.bit_count()==1:
   bs=(bk&-bk).bit_length()-1;ws=(wk&-wk).bit_length()-1
   dr=abs(bs//4-ws//4);df=abs((bs%4)*2+bs//4%2-((ws%4)*2+ws//4%2))
   if dr+df==2 and (dr==0 or df==0):sc+=6 if Y else -6
  if mat>0:
   sc-=DS(bk,W)*12;x=wk
   while x:
    b=x&-x;s=b.bit_length()-1;x^=b
    r=s//4;f=(s%4)*2+r%2
    if r in (0,7) or f in (0,7):sc+=32
  else:
   sc+=DS(wk,B)*12;x=bk
   while x:
    b=x&-x;s=b.bit_length()-1;x^=b
    r=s//4;f=(s%4)*2+r%2
    if r in (0,7) or f in (0,7):sc-=32
 return sc+2 if Y==0 else -sc+2
def OR(mv,tm,ply):
 k0,k1=KL[ply];sm=[]
 for m in mv:
  f,t,c,_=m;ft=f*32+t
  if ft==tm:s=1<<28
  elif c:
   s=(1<<24)+(c&K).bit_count()*230+(c&~K).bit_count()*100
   if not K>>f&1 and (t>27 if Y==0 else t<4):s+=100
  elif ft==k0:s=1<<22
  elif ft==k1:s=(1<<22)-1
  else:s=H[f][t]
  sm.append((s,m))
 sm.sort(reverse=True)
 return [m for _,m in sm]
def QS(a,b,ply):
 global N,AB
 N+=1
 if N>=BG:AB=1;return 0
 if Q>39 or R+ply>399:return -12 if EV()>0 else 12 if EV()<0 else 0
 mv,ic=G()
 if not mv:return -100000+ply
 if not ic:
  s=EV();return s if s>=b else (a if s<=a else s)
 mv=OR(mv,0,ply);bst=-100001
 for m in mv:
  MK(m);s=-QS(-b,-a,ply+1);UM()
  if AB:return 0
  if s>bst:bst=s
  if s>a:a=s
  if a>=b:break
 return bst
def S(d,a,b,ply,nk=0):
 global N,AB,B,W,K,Y,Q
 N+=1
 if N>=BG:AB=1;return 0
 if Q>39 or R+ply>399:return -12 if EV()>0 else 12 if EV()<0 else 0
 if d<1:return QS(a,b,ply)
 key=(B,W,K,Y|(Q<<1)|(R<<7))
 if ply and key in PT:return EV()+12
 e=TT.get(key);tm=0
 if e:
  tm=e[3]
  if e[0]>=d:
   s=e[1]-(ply if e[1]>90000 else -ply if e[1]<-90000 else 0)
   if e[2]==1:return s
   if e[2]==2 and s>=b:return s
   if e[2]==3 and s<=a:return s
 mv,ic=G()
 if not mv:return -100000+ply
 if ply and d<3 and not ic and EV()+(120 if d==1 else 220)<=a:return a
 if ply and not nk and d>=3 and not ic and (B|W).bit_count()>10 and EV()>=b:
  ST.append((B,W,K,Y,Q));Q+=1;Y^=1
  ns=-S(d-3,-b,-b+1,ply+1,1)
  B,W,K,Y,Q=ST.pop()
  if AB:return 0
  if ns>=b:return ns
 mv=OR(mv,tm,ply);a0=a;bst=-100001;bm=mv[0]
 ext=1 if ic and 1<d<4 and ply<48 else 0
 PT.add(key)
 for i,m in enumerate(mv):
  MK(m)
  if i==0:s=-S(d-1+ext,-b,-a,ply+1)
  else:
   rd=(2 if d>4 and i>6 else 1) if d>2 and i>2 and not ic and not m[2] else 0
   s=-S(d-1+ext-rd,-a-1,-a,ply+1)
   if not AB and a<s<b:s=-S(d-1+ext,-b,-a,ply+1)
  UM()
  if AB:PT.discard(key);return 0
  if s>bst:bst=s;bm=m
  if s>a:a=s
  if a>=b:
   if not m[2]:
    ft=m[0]*32+m[1];kl=KL[ply]
    if kl[0]!=ft:kl[1]=kl[0];kl[0]=ft
    hh=H[m[0]];hh[m[1]]+=d*d-hh[m[1]]*d*d//2048
   break
 PT.discard(key)
 flag=1 if a0<bst<b else (3 if bst<=a0 else 2)
 sv=bst+(ply if bst>90000 else -ply if bst<-90000 else 0)
 if not e or d>=e[0]:TT[key]=(d,sv,flag,bm[0]*32+bm[1])
 return bst
def BD():
 pc=(B|W).bit_count()
 base=4500 if pc>20 else 6500 if pc>16 else 10000 if pc>12 else 18000 if pc>8 else 30000
 left=(3600000-SP)//max(1,(25-GM)*32+10)
 return max(3000,min(base,left*8//5))
def RT(pl,gm=1):
 global R,N,BG,AB,SP,GM
 R=pl;GM=gm
 mv,ic=G(1)
 if len(mv)==1:return mv[0]
 if pl==3:
  x=(B*2654435761^W*2246822507^K*3266489917^Y^129300)&M;x^=x>>16;x=x*2147483645&M;x^=x>>15;h=x&4095;a=0
  for i,g in enumerate(GB):
   a+=g
   if a==h:
    q=NB[i//2]>>(0 if i%2 else 4)&15
    if q<len(mv):return mv[q]
   if a>h:break
 BG=BD();N=0
 PT.clear();PT.add((B,W,K,Y|(Q<<1)|(R<<7)))
 bst=mv[0];pr=0
 for d in range(1,41):
  AB=0;w=35
  a,b=(-100001,100001) if d<5 else (pr-w,pr+w)
  while True:
   AB=0;mv=OR(mv,bst[0]*32+bst[1],0);cur=None;ca=a
   for i,m in enumerate(mv):
    MK(m)
    s=-S(d-1,-b,-ca,1) if i==0 else -S(d-1,-ca-1,-ca,1)
    if not AB and i and ca<s<b:s=-S(d-1,-b,-ca,1)
    UM()
    if AB:break
    if cur is None or s>cur[0]:cur=(s,m)
    if s>ca:ca=s
   if AB:break
   if cur[0]<=a:a=max(-100001,a-w);w*=2;continue
   if cur[0]>=b:b=min(100001,b+w);w*=2;continue
   break
  if AB:break
  bst=cur[1];pr=cur[0]
  if pr>99899:break
 SP+=N
 return bst
def PA(pos):
 global B,W,K,Y,Q
 s=pos.split();B=W=K=0
 for i,ch in enumerate(s[0]):
  if ch=='b':B|=1<<i
  elif ch=='B':B|=1<<i;K|=1<<i
  elif ch=='w':W|=1<<i
  elif ch=='W':W|=1<<i;K|=1<<i
 Y=0 if s[1]=='b' else 1;Q=int(s[2])
def SN(s):return chr(97+(s%4)*2+s//4%2)+str(s//4+1)
def PO(p,body):return json.load(q.urlopen(q.Request(U+p,data=json.dumps(body).encode())))
def CH(g):
 try:
  PA(g["position"]);m=RT(g["plies"],g["game"])
  mv=''.join(SN(s) for s in m[3])
  return mv if mv in g["legal_moves"] else g["legal_moves"][0]
 except Exception:return g["legal_moves"][0]
g=PO("/game",{});cur=None
while g["status"]!="done":
 if g["game"]!=cur:
  cur=g["game"];TT.clear();H=[[0]*32 for _ in range(32)];KL=[[0,0] for _ in range(80)]
 while g["status"]=="your_move":g=PO("/move",{"game":g["game"],"move":CH(g)})
 g=PO("/game",{})
