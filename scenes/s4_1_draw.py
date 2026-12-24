"""the face sui draws from memory: mouse strokes in canvas pixels (canvas 1152 x 648)"""
import math,numpy as np
def cv(*p,n=16):
    """smooth curve through the points (centripetal Catmull-Rom)"""
    P=[np.array(a,float) for a in p];P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];o=[]
    for i in range(1,len(P)-2):
        a,b,c,d=P[i-1:i+3];k=[0]
        for u,v in((a,b),(b,c),(c,d)):k.append(k[-1]+max(1e-3,math.hypot(*(v-u)))**.5)
        for t in np.linspace(k[1],k[2],n,endpoint=False):
            f=lambda u,v,s,e:u*(e-t)/(e-s)+v*(t-s)/(e-s);A1,A2,A3=f(a,b,k[0],k[1]),f(b,c,k[1],k[2]),f(c,d,k[2],k[3]);o.append(f(f(A1,A2,k[0],k[2]),f(A2,A3,k[1],k[3]),k[1],k[2]))
    return o+[P[-2]]
def hand(p,seed,px=2.,soft=1):
    """slow wobble of a tired hand, smooth"""
    a=np.array(p,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(a,axis=0).T))];r=np.random.default_rng(seed);w=np.zeros_like(a)
    for f in(1/230,1/110,1/60):
        for j in(0,1):w[:,j]+=r.normal(0,px*(f*230)**-.6)*np.sin(2*math.pi*f*d+r.uniform(0,6.3))
    q=np.arange(0,d[-1]+3,3);a=a+w;a=np.stack([np.interp(q,d,a[:,j]) for j in(0,1)],1);k=np.hanning(soft+2)[1:-1];k/=k.sum()
    return[tuple(map(float,v)) for v in np.stack([np.convolve(np.pad(a[:,j],soft//2,'reflect',reflect_type='odd'),k,'valid') for j in(0,1)],1)]
def spot(x,y,r):return[(x+r*k/26*math.cos(k*.75),y+r*k/26*math.sin(k*.75)) for k in range(27)]
O=(540,318)
def at(s):return[(x+O[0],y+O[1]) for x,y in s]
head=cv((0,-155),(-74,-128),(-108,-64),(-112,14),(-92,86),(-44,140),(4,154),(56,134),(98,74),(114,-6),(106,-78),(78,-124),(30,-150))      # does not close
hair=cv((-196,214),(-166,150),(-176,80),(-150,10),(-158,-70),(-122,-150),(-50,-198),(30,-204),(104,-172),(150,-98),(148,-10),(172,60),(160,140),(204,206))
fringe=cv((-6,-196),(-58,-150),(-98,-62),(-70,-104),(-28,-150),(-46,-72),(-14,-118),(8,-164),(14,-74),(30,-112),(38,-176),(62,-104),(104,-50))
eyeL=cv((-72,-6),(-50,-28),(-22,-10),(-46,4),(-70,-4))[:-6]+spot(-46,-11,8)
eyeR=cv((26,-16),(54,-36),(84,-12),(58,0),(30,-10))[:-6]+spot(56,-17,9)
nose=cv((8,14),(-4,42),(-10,58),(4,64),(16,58))
mouth=cv((-40,92),(-14,104),(18,104),(44,88),(54,78))
mole=spot(-34,34,3.4)
neck=cv((-34,150),(-34,186),(-54,212),(-110,232));neck2=cv((44,144),(42,182),(66,208),(126,226))
FACE=[at(hand(s,i+3,p,(31,25,5,3,3,3,3,5,5,1)[i])) for i,(s,p) in enumerate(((head,3.2),(hair,3.),(fringe,2.),(eyeL,.7),(eyeR,.7),(nose,.8),(mouth,1.2),(neck,1.4),(neck2,1.4),(mole,.1)))]
if __name__=='__main__':
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1152,648),'white');d=ImageDraw.Draw(im)
    for s in FACE:
        d.line(s,fill=0,width=6,joint='curve')
    b=im.copy();ImageDraw.floodfill(b,(O[0]+60,O[1]+60),(255,174,201));c=Image.new('RGB',(1152,1296));c.paste(im,(0,0));c.paste(b,(0,648));c.save('/tmp/s41_face.png');print([round(len(s)*3) for s in FACE])
