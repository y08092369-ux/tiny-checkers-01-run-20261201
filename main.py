import json,os,urllib.request as u
U=os.environ['MAKEFUN_ENV_URL']
B=[1<<i for i in range(32)]
S=[-1]*128;J=[-1]*128
M=[0]*32;K=[0]*32
for q in range(32):
 r=q//4;f=q%4*2+(r&1);m=(0,0,2,4,7,11,16,0)[r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 M[q]=m;K[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d in range(4):
  a=d//2*2-1;c=d%2*2-1
  for k in(1,2):
   x,y=r+k*a,f+k*c
   if 0<=x<8 and 0<=y<8:(S if k<2 else J)[q*4+d]=x*4+y//2
Z=[(i+1)*0x9E3779B97F4A7C15&0xFFFFFFFFFFFFFFFF for i in range(299)]
T={}
def ps(p):
 s=p.split();b=w=k=h=0
 for i,c in enumerate(s[0]):
  j='bBwW'.find(c)
  if j>=0:
   if j<2:b|=B[i]
   else:w|=B[i]
   if j&1:k|=B[i]
   h^=Z[j*32+i]
 t=s[1]=='w';h^=Z[128]*t
 return b,w,k,t,int(s[2]),h
def jm(a,s,g,f,l,o,t,T,O,d):
 c=(15<<28,15)[d];n=0
 for e in range(f,l+1):
  v=J[s*4+e];m=S[s*4+e]
  if v>=0 and not o&B[v] and t&B[m]:
   n=1;y=T|B[m]
   if not g and c&B[v]:O.append(a|(v<<5)|(y<<10))
   else:jm(a,v,g,f,l,o&~B[m],t&~B[m],y,O,d)
 if not n and T:O.append(a|(s<<5)|(T<<10))
def gn(b,w,k,s):
 u=w if s else b;t=b if s else w;o=b|w;O=[];P=[]
 m=u
 while m:
  z=m&-m;q=z.bit_length()-1;m^=z;g=bool(k&z);f=0 if g or s else 2;l=1 if s and not g else 3
  jm(q,q,g,f,l,o^z,t,0,O,s)
  for d in range(f,l+1):
   v=S[q*4+d]
   if v>=0 and not o&B[v]:P.append(q|(v<<5))
 return(O,1)if O else(P,0)
def ev(b,w,k,s):
 a=p=n=0
 for m,sg in((b,1),(w,-1)):
  while m:
   z=m&-m;q=z.bit_length()-1;m^=z;y=q if sg>0 else 31-q;n+=1;a+=sg*(100+100*(k&z!=0));p+=sg*(K[y] if k&z else M[y])
 v=a+p+int(a*(24-n)/96)
 return v-2*v*s
def ap(b,w,k,s,h,f,t,c,v):
 x,y=B[f],B[t]
 if s==0:b=(b^x)|y;w&=~c
 else:w=(w^x)|y;b&=~c
 g=bool(k&x);d=(not g)and((s==0 and t>=28)or(s==1 and t<4));n=k&~c&~x
 if g or d:n|=y
 h^=Z[(s*2+g)*32+f];h^=Z[(s*2+(g or d))*32+t]
 z=1-s;e=c
 while e:
  u=e&-e;q=u.bit_length()-1;e^=u;h^=Z[(z*2+bool(k&u))*32+q]
 h^=Z[128]
 return b,w,n,z,0 if c else v+1,h
def sr(b,w,k,s,v,h,p,d,a,z):
 global N,X
 N+=1
 if N>=D:X=1;return 0
 if v>=40:return 0
 m,c=gn(b,w,k,s)
 if not m:return -100000+p
 y=G+p
 if y>=400:return 0
 if d<=0 and not c:return ev(b,w,k,s)
 q=h^Z[129+v]
 if y>272:q^=Z[570-y]
 tm=-1;e=T.get(q)
 if e is not None:
  u,o,g,n=e
  if o>=d:
   u+=p*((u<-99000)-(u>99000))
   if g==1 or(g==2 and u>=z)or(g==3 and u<=a):return u
  tm=n
 r=[]
 for mv in m:
  f=mv&31;t=(mv>>5)&31;c=mv>>10
  if mv==tm:sc=1<<62
  elif c:sc=(1<<60)+c.bit_count()*100+(c&k).bit_count()*100+(100 if(s==0 and t>=28)or(s==1 and t<4)else 0)
  elif mv==I[p*2]or mv==I[p*2+1]:sc=(1<<59)-(mv==I[p*2+1])
  else:sc=H[s*1024+f*32+t]
  r.append((-sc,mv,f,t,c))
 r.sort()
 a0=a;bs=-100001;bm=0
 for _,mv,f,t,c in r:
  sc=-sr(*ap(b,w,k,s,h,f,t,c,v),p+1,d-1,-z,-a)
  if X:return 0
  if sc>bs:bs=sc;bm=mv
  if sc>a:a=sc
  if a>=z:
   if not c:
    if I[p*2]!=mv:I[p*2+1]=I[p*2];I[p*2]=mv
    H[s*1024+f*32+t]+=d*d+1
   break
 u=bs+p*((bs>99000)-(bs<-99000))
 fl=3 if bs<=a0 else(2 if bs>=z else 1)
 T[q]=(u,d,fl,bm)
 return bs
def rt(b,w,k,s,v,y,l,h):
 global N,D,X,I,H,G
 G=y;I=[0]*256;H=[0]*2048;D=13000*(len(l)>1)
 if y>240:D//=3
 elif y>120:D//=2
 if len(T)>1e6:T.clear()
 sc={};o=l;bm=l[0];N=0;X=0;ky=lambda m:-sc.get(m,0)
 for d in range(1,33):
  a=-100001
  o.sort(key=ky)
  for mv in o:
   f=mv&31;t=(mv>>5)&31;c=mv>>10
   z=-sr(*ap(b,w,k,s,h,f,t,c,v),1,d-1,-100001,-a)
   if X:break
   sc[mv]=z
   if z>a:a=z
  if X:break
  bm=max(o,key=sc.get)
 return bm
def ch(p,L,g):
 b,w,k,s,v,h=ps(p);l=[];o={}
 for m in L:
  t=tuple((int(b)-1)*4+((ord(a)-97)>>1)for a,b in zip(m[0::2],m[1::2]));c=0
  for a,z in zip(t,t[1:]):
   c|=sum(B[S[a*4+d]]for d in range(4)if J[a*4+d]==z)
  x=t[0]|(t[-1]<<5)|(c<<10);l.append(x);o[x]=m
 return o[rt(b,w,k,s,v,g['plies'],l,h)]
def po(p,y):
 try:return json.load(u.urlopen(U+p,json.dumps(y).encode()))
 except Exception:return{'status':0}
def main():
 while 1:
  g=po('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   L=g['legal_moves'];m=ch(g['position'],L,g)
   if m not in L:m=L[0]
   r=po('/move',{'game':g['game'],'move':m})
   if r['status']==0:g=po('/game',{});continue
   g=r
main()
