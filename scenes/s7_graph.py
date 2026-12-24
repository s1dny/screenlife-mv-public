"""where every note of the graph sits at time t. Units = screen pixels at zoom 1, y down"""
import numpy as np,json,math
D=np.load('assets/s7/bust2.npz');SONG=json.load(open('assets/data/song.json'));CUT=-330;G=14.3
_k=(D['y']>CUT);BX=D['x'][_k]*1.12;BY=-(D['y'][_k]-60)*1.12;BS=D['S'][:,_k].astype('f4');BA=D['A'];_u=((BS[(BA<=-.34)|((BA>=.5)&(BA<=1.05))])>=0).any(0);BX,BY,BS=BX[_u],BY[_u],BS[:,_u];N=len(BX);R=np.random.default_rng(7)
kick=lambda t:SONG['kick'][max(0,min(len(SONG['kick'])-1,int(t*60)))]
B=lambda n:129.34+.36541*n
eio=lambda p:np.where(p<.5,4*p**3,1-(-2*p+2)**3/2)
DL=R.random(N)*.4
def _far():
    a=np.arctan2(BY,BX)+R.normal(0,.05,N);r=690+np.abs(R.normal(0,1,N))*150+R.random(N)*60;return np.stack([np.cos(a)*r*1.12,np.sin(a)*r*.95],1).astype('f4')
FAR=_far()
def cells(a,b,g=G):
    return np.array([(x+(j%2)*g/2,y) for j,y in enumerate(np.arange(-b,b+1,g*.866)) for x in np.arange(-a,a+1,g)],'f4')
HUB=int(np.argmin(np.hypot(BX-20,BY-210)))                     # the note "you"
KEY=dict(slu=int(np.argmin(np.hypot(BX-78,BY+60))),said=int(np.argmin(np.hypot(BX+95,BY-150))))
def shade(th):
    k=float(np.interp(th,BA,np.arange(len(BA))));i=min(len(BA)-2,int(k));f=k-i;a,b=BS[i],BS[i+1];return np.where((a if f<.5 else b)<0,-1,np.maximum(a,0)*(1-f)+np.maximum(b,0)*f)
INK=np.array([24,24,28.]);BONE=np.array([236,233,228.]);ICE=np.array([150,178,245.]);RED=np.array([233,49,71.]);VIO=np.array([138,92,245.]);DIM=np.array([72,72,78.])
def tone(s,dark,q=7):
    s=np.round(np.clip(s,0,1)**.85*q)/q;s=s[:,None]                 # a handful of colour groups
    return (DIM*.72)*(1-s)+BONE*s if dark else INK*(1-s)+np.array([196,200,214.])*s
def blank(dark):return FAR.copy(),np.tile(DIM if dark else np.array([170,170,176.]),(N,1))
NEAR=np.hypot(BX-BX[HUB],BY-BY[HUB])<24;NEAR[HUB]=False
def bust(t,th,dark):
    P,C=blank(dark);s=shade(th);v=(s>=0)&~NEAR;P[v]=np.stack([BX,BY],1)[v];C[v]=tone(s[v]*(1+.3*kick(t)),dark);C[HUB]=RED if v[HUB] else C[HUB];return P,C
# before it is anything: the round cloud every graph settles into. Same notes, same bearings
KX=4.7;_k=np.arange(N)+.5;_t=np.stack([np.cos(_k*2.399963),np.sin(_k*2.399963)],1)*(470*np.sqrt(_k/N))[:,None]*(1.1,.97);_o=np.argsort(np.hypot(BX,(BY-60)*1.05));BALL=np.empty((N,2),'f4')
for _i in np.array_split(np.arange(N),32):                         # ring by ring, by bearing
    _n=_o[_i];_n=_n[np.argsort(np.arctan2(BY[_n]-60,BX[_n]))];_p=_t[_i];BALL[_n]=_p[np.argsort(np.arctan2(_p[:,1],_p[:,0]))]
_x,_y=BALL.T.copy();BALL+=R.normal(0,3.2,(N,2)).clip(-6,6)+np.stack([13*np.sin(_y/41+_x/90)+9*np.sin(_x/33),13*np.cos(_x/47-_y/70)+9*np.cos(_y/29+1)],1)
_r=np.hypot(_x/1.1,_y/.97)/470;BALL*=(1+(np.maximum(0,_r-.86)*R.gamma(1.3,1,N)*1.5).clip(0,.32))[:,None];BALL[HUB]=(14,30);_g=R.choice([.2,.35,.5,.65],N,p=[.2,.4,.3,.1])
for _i in(HUB,*KEY.values()):                                      # room for their names
    _d=BALL-BALL[_i];_r=np.hypot(*_d.T);_c=(_r<15)&(_r>0);BALL[_c]=BALL[_i]+_d[_c]/_r[_c][:,None]*(15+_r[_c][:,None]*.3)
def ball(t,dark,x=1):
    """the cloud, x times as wide"""
    C=tone(_g,dark);C[HUB]=RED;return BALL*x*(1+.012*kick(t)*(x==1)),C
def key(i):
    """where the note i is while the graph is close up"""
    return BALL[i]*KX
def gather(t,dark,p):
    """the cloud pulls itself into the head and shoulders, p 0..1"""
    a,b=ball(t,dark),bust(t,TH(t),dark);e=eio(np.clip((p-DL*.9)/.64,0,1))[:,None];d=b[0]-a[0];n=np.stack([-d[:,1],d[:,0]],1);return a[0]+d*e+n*(np.sin(e*math.pi)*.10*SW[:,None]),a[1]*(1-e)+b[1]*e
def assign(c):
    P=FAR.copy();a=np.argsort(np.arctan2(c[:,1],c[:,0]));c=c[a];o=np.argsort(np.arctan2(BY,BX));i=o[np.linspace(0,N-1,len(c)).astype(int)];P[i]=c;return P,i
SC=cells(900,440);SC=SC[np.sqrt(np.abs(SC[:,0])/900)+np.sqrt(np.abs(SC[:,1])/440)<1.01]
SP,SI=assign(SC)
def star(t,dark,col=ICE):
    P,C=blank(dark);c=SP[SI];h=np.sqrt(np.abs(c[:,0])/900)+np.sqrt(np.abs(c[:,1])/440);k=1-h.clip(0,1);P[SI]=c*(1+.05*kick(t))
    m=np.round((k*1.6).clip(0,1)*5)/5;C[SI]=(BONE if dark else INK)*m[:,None]+col*(1-m[:,None]);return P,C
def disc(r,n):
    k=np.arange(n)+.5;a=k*2.399963;q=r*np.sqrt(k/n);return np.stack([q*np.cos(a),q*np.sin(a)],1).astype('f4')
MR=124;_c=disc(MR,226);MP,MI=assign(np.concatenate([_c+((m-3)*266,0) for m in range(7)]))
def lit(u,ph):
    x,y=u[:,0],u[:,1];e=np.sqrt(np.clip(1-y*y,0,1));ph=ph%(2*math.pi);return x>math.cos(ph)*e if ph<math.pi else x<-math.cos(ph)*e
def moons(t,step,dark):
    P,C=blank(dark);P[MI]=MP[MI];c=MP[MI];m=np.round(c[:,0]/266+3).astype(int).clip(0,6);u=np.stack([(c[:,0]-(m-3)*266)/MR,c[:,1]/MR],1);l=np.zeros(len(c),bool)
    for j in range(7):k=m==j;l[k]=lit(u[k],(j+1+step)/8*2*math.pi)
    C[MI]=np.where(l[:,None],BONE if dark else INK,DIM*.62 if dark else np.array([214,214,218.]));return P,C
OC=disc(395,1700);OP,OI=assign(OC)
def moon(t,ph,dark):
    P,C=blank(dark);P[OI]=OP[OI];l=lit(OP[OI]/395,ph);C[OI]=np.where(l[:,None],BONE if dark else INK,DIM*.62 if dark else np.array([214,214,218.]));return P,C
SW=R.normal(size=N);VX=R.normal(size=(N,2))
def mix(a,b,p):
    if p<=0:return a
    if p>=1:return b
    e=eio(np.clip((p-DL)/.6,0,1))[:,None];d=b[0]-a[0];n=np.stack([-d[:,1],d[:,0]],1);return a[0]+d*e+n*(np.sin(e*math.pi)*.16*SW[:,None]),a[1]*(1-e)+b[1]*e
def boom(a,k):P,C=a;return P+P*k*(.6+2*DL[:,None])+VX*k*170,C
TH=lambda t:float(np.interp(t,[B(12),B(16)],[.72,1.0]))
def dark(t):
    if t<B(16):return not(B(2)<=t<B(3) or B(8)<=t<B(12))
    if t<B(20):return int(round((t-B(16))/.36541-.5))%2==0
    return True
def state(t):
    d=dark(t)
    if t<B(4):return ball(t,d,KX)
    if t<B(8):p=min(1,(t-B(4))/(B(7.6)-B(4)));return ball(t,d,1+(KX-1)*(1-eio(np.array(p))))
    if t<B(12):return ball(t,d)
    if t<B(16):return gather(t,d,(t-B(12))/(B(15.9)-B(12)))
    if t<B(20):return mix(bust(t,TH(B(16)),d),star(t,d,ICE if d else RED),(t-B(16))/.5)
    if t<B(28):return mix(star(t,d),moons(t,math.floor((t-B(20))/.36541+1e-6),d),(t-B(20))/.5)
    b=bust(t,-.55+(t-B(28))*.1,d);k=t-B(28)-.02
    return boom(b,max(0,k)**1.6*1.5 if t<B(30) else max(0,.18-(t-B(30))*.5))
# small panes: a year of notes each
def coarse(m):
    P=np.stack([BX,BY],1);v=(BS[(BA<=-.34)]>=0).all(0);g=26
    while 1:
        c=cells(480,440,g);d=[np.where(v,np.hypot(*(P-q).T),1e9) for q in c];i=np.array([x.argmin() for x in d]);k=np.array([x.min() for x in d])<G*.8
        if k.sum()<=m:return c[k],i[k]
        g+=1
def small(kind,t,m,k=0):
    """positions and colours for a pane with m notes, in the same +-430 box; the notes left over go to the rim"""
    a=np.linspace(0,2*math.pi,m,endpoint=False)*7.3;P=np.stack([np.cos(a)*900,np.sin(a)*800],1).astype('f4');C=np.tile(DIM,(m,1))
    if kind=='bust':
        c,i=_C;s=shade((-.55,-.36)[k%2])[i];P[:len(i)]=c;C[:len(i)]=tone(s,True)
    elif kind=='moon':
        c=disc(395,m-40);P[:len(c)]=c;C[:len(c)]=np.where(lit(c/395,(k+1)/8*2*math.pi)[:,None],BONE,DIM*.62)
    else:
        c=cells(430,430,27);q=np.sqrt(np.abs(c[:,0])/430)+np.sqrt(np.abs(c[:,1])/430);c=c[q<1.03];q=q[q<1.03];o=np.argsort(q)[:m];c,q=c[o],q[o].clip(0,1);P[:len(c)]=c;C[:len(c)]=BONE*(1-q[:,None])+(ICE,RED)[k%2]*q[:,None]
    return P*(1+.04*kick(t)),C
_C=coarse(350)
def cam(t):
    """centre x,y and zoom"""
    q=lambda i,z,dx=0,dy=0:(*(key(i)+(dx,dy)),z)
    if t<B(1):return q(HUB,3*(1+.10*(t-B(0))))
    if t<B(2):return q(KEY['slu'],3.8*(1+.10*(t-B(1))))
    if t<B(3):return q(KEY['said'],3.4)
    if t<B(4):return q(HUB,2.2)
    if t<B(7.8):p=(t-B(4))/(B(7.8)-B(4));e=1-(1-p)**3;x,y,z=q(HUB,2.2);return x*(1-e),y*(1-e),z*(.95/z)**e
    k=1+.014*kick(t)
    if t<B(8.0):return 0,0,.95*k
    if t<B(12):e=1-(1-min(1,(t-B(8))/.45))**3;return 410*e,0,.95*k
    if t<B(16):e=(1-min(1,(t-B(12))/.6))**3;return 410*e,0,(.95+.03*(1-e))*k
    return 0,0,.98*k
# links between neighbouring notes, and from "you" to notes all over
def links():
    r=np.random.default_rng(3);L=set();P=np.stack([BX,BY],1)
    for i in range(N):
        if r.random()<.55:
            d=np.hypot(*(P-P[i]).T);c=np.argsort(d)[1:19];L.add((i,int(r.choice(c))))
    for j in r.choice(N,64,False):
        if j!=HUB:L.add((int(j),HUB))
    for h in KEY.values():
        for j in np.argsort(np.hypot(*(P-P[h]).T))[1:140:9]:L.add((int(j),h))
    return sorted(L)
def fade(t):
    """the Text fade slider: labels while we read them, none once it is a shape"""
    return float(np.interp(t,[B(4),B(5.5)],[0,2]))
