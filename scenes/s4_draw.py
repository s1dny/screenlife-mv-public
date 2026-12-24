"""sui's drawings of "you", mouse strokes in canvas pixels (about 1000 x 560). No Windows needed."""
import math,random,numpy as np
def cv(*p,n=14):
    P=[p[0],*p,p[-1]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=map(np.array,P[i-1:i+3])
        for t in np.linspace(0,1,n,endpoint=False):o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o+[np.array(p[-1],float)]
def shaky(S,seed,px=2.6):
    """a hand on a mouse at half past one"""
    r=np.random.default_rng(seed);o=[]
    for s in S:
        a=np.array(s,float);n=len(a);k=max(2,n//7);x=np.linspace(0,1,k);q=np.linspace(0,1,n)
        if n>4:a=a+np.stack([np.interp(q,x,r.normal(0,px,k)) for _ in(0,1)],1)
        o.append([tuple(v) for v in a])
    return o
def T(S,x,y,k=1.,kx=None):return[[(x+a*(kx or k),y+b*k) for a,b in s] for s in S]
def loop(rx,ry,a0=-100,a1=265,sk=0):return[(rx*math.cos(math.radians(a))+sk*math.sin(math.radians(a)),ry*math.sin(math.radians(a))) for a in np.linspace(a0,a1,40)]
def zig(x0,x1,y0,y1,n):return[p for i in range(n) for p in((x0+(x1-x0)*i/n,y0),(x0+(x1-x0)*(i+.5)/n,y1))]
def scrib(f,n,seed):r=random.Random(seed);return cv(*[f(i/n,r) for i in range(n+1)],n=6)
dot=lambda x,y,r=5:[(x+r*math.cos(a),y+r*math.sin(a)) for a in np.linspace(0,13,16)]
# the parts, face centred on 0,0
head=loop(104,140,sk=6);L=cv((-8,-150),(-90,-140),(-138,-50),(-128,60),(-150,178));L2=cv((-14,-146),(-70,-110),(-112,-30),(-116,60),(-124,168));Rr=cv((-6,-152),(84,-146),(136,-60),(130,50),(158,170));R2=cv((2,-146),(70,-112),(106,-40),(118,70),(128,164))
eyes=[cv((-62,-14),(-44,-26),(-24,-14)),dot(-43,-9),cv((24,-18),(46,-28),(66,-12)),dot(46,-10)]
nose=cv((2,4),(-12,44),(8,50));mouth=cv((-32,84),(0,96),(38,80));neck=[cv((-36,136),(-38,180),(-140,214)),cv((34,138),(40,182),(150,212))]
def first():return shaky(T([head,L,Rr,eyes[0]+eyes[1],eyes[2]+eyes[3],nose,mouth],470,240,1.12),1)
def second():
    hair=scrib(lambda p,r:(-150+300*p+r.uniform(-16,16),(-172+150*(2*p-1)**2) if int(p*36)%2 else (-110+250*abs(2*p-1)**1.2)),36,3)
    return shaky(T([loop(112,132,-80,290,-14),hair,dot(-46,-4,8)+dot(-46,-4,3),dot(40,-16,8),cv((-26,72),(6,62),(40,86))],520,250,1.2),2,3)
def best():
    h1=scrib(lambda p,r:(-118-26*p+r.uniform(-22,14),-120+300*p+(26 if int(p*30)%2 else -26)),30,5);h2=scrib(lambda p,r:(118+22*p+r.uniform(-14,22),-120+300*p+(26 if int(p*30)%2 else -26)),30,6);fr=zig(-92,96,-128,-62,8)
    return shaky(T([head,L,Rr,h1,h2,fr,*eyes,nose,mouth,*neck],480,250,1.05),4)
def stick():return shaky(T([loop(52,56),[(0,56),(4,210)],[(4,210),(-60,330)],[(4,210),(66,326)],[(2,100),(-80,170)],cv((2,100),(70,60),(104,-20)),cv((-30,-50),(-70,0),(-66,60)),cv((30,-50),(66,0),(70,56)),dot(-16,-8,3),dot(18,-8,3),cv((-16,18),(0,28),(18,16))],500,110,1.2),5)
def close_():return shaky(T([cv((-300,-30),(-190,-110),(-70,-20),(-190,40),(-300,-30)),dot(-188,-30,34),cv((60,-20),(190,-120),(310,-30),(180,44),(60,-20)),dot(190,-32,34),cv((-150,200),(0,250),(170,190))]+[cv((-270+i*50,-70-18*(i%4)),(-290+i*50,-118-18*(i%3))) for i in range(5)],480,230),6,3)
def profile():return shaky(T([cv((60,-190),(-40,-180),(-96,-110),(-92,-50),(-170,20),(-96,34),(-116,66),(-88,76),(-104,104),(-60,150),(20,150),(24,230)),cv((-86,-120),(20,-150),(130,-90),(150,60),(180,230)),cv((60,-190),(170,-130),(210,40),(214,230)),cv((-78,-52),(-46,-58)),dot(-60,-40,6),scrib(lambda p,r:(40+130*p+r.uniform(-20,20),-120+300*r.random()),22,8)],490,250,1.1),7)
def hairy():return shaky(T([loop(96,126),scrib(lambda p,r:(170*math.cos(p*44)*(.65+.35*r.random()),-20+190*math.sin(p*44)*(.65+.35*r.random())),110,9),dot(-34,0,7),dot(36,4,7)],500,270,1.15),8)
def back():return shaky(T([loop(110,140,sk=4),scrib(lambda p,r:(-108+216*p+r.uniform(-8,8),-120 if int(p*44)%2 else 190+r.uniform(-20,20)),44,10),*neck],500,230,1.1),9)
def crossed():return first()+shaky([scrib(lambda p,r:(280+400*p+r.uniform(-30,30),40 if int(p*20)%2 else 490),20,11)],10,5)
def two():return shaky(T([*[[(a+x,b) for a,b in s] for x in(-90,110) for s in(loop(40,44),[(0,44),(0,180)],[(0,180),(-40,290)],[(0,180),(40,290)],dot(-12,-6,3),dot(13,-6,3))],cv((-90,90),(10,160),(110,90)),cv((-90,90),(-150,150)),cv((110,90),(170,150)),cv((82,-34),(62,20),(66,80)),cv((138,-34),(160,20),(154,80))],480,130,1.2),12)
def sheep():
    f=[p for i in range(11) for p in[(170*math.cos(a)+34*math.cos(b),100*math.sin(a)+30*math.sin(b)) for a in[i*2*math.pi/11] for b in np.linspace(a-1.7,a+1.7,9)]]
    return shaky(T([f,loop(46,56,0,360)and[(x-236,y-26) for x,y in loop(46,56,0,362)],dot(-252,-34,4),dot(-220,-34,4),cv((-254,4),(-236,12),(-220,2)),*[[(x,110),(x+4,190)] for x in(-90,-50,60,100)]],520,250,1.1),13)
globals()['close']=close_
ALL=dict(first=first,second=second,best=best,stick=stick,close=close_,profile=profile,hairy=hairy,back=back,crossed=crossed,two=two,sheep=sheep)
if __name__=='__main__':
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(3000,2240),'white')
    for i,(n,f) in enumerate(ALL.items()):
        c=Image.new('RGB',(1000,560),'white');d=ImageDraw.Draw(c)
        for s in f():d.line(s,fill=0,width=6,joint='curve')
        d.rectangle((0,0,999,559),outline='red');d.text((9,9),n,fill='red');im.paste(c,(i%3*1000,i//3*560))
    im.resize((1500,1120)).save('out/draw.png')
