# (70.15-81.85) the breakdown: sui drags you.png into the middle of the desktop and everything on it starts to circle around it, then follows when it is moved. right click, refresh.
import sys;sys.path.insert(0,'scenes')
from s4_lib import *
A,B=4209/60,4911/60;CX,CY=960,478;K=1.9
clean_menu();ic=desktop();clock('01:58',25);me=ic.i('you.png');H=list(ic.home);n=len(H);print('icons',n);hx,hy=H[me]
# --- the second drag: you.png is carried round in a slow loop and put down at DROP
D0,D1=76.62,78.55;loop=lambda q:(CX+(DROP[0]-CX)*q+165*math.sin(2*math.pi*q),CY+(DROP[1]-CY)*q-24*(1-math.cos(2*math.pi*q)))
def carry(t):q=lin(t,D0,D1);return loop(q*q*(3-2*q))
# --- pace of the circling: slow, a rush, slower and slower
SP=((70,.8),(73.0,1.1),(74.8,3.2),(76.5,1.6),(78.4,1.5),(80.2,.55),(81.35,.12));g_=np.arange(70,83,1/240);PH=np.cumsum(np.interp(g_,[a for a,_ in SP],[b for _,b in SP]))/240;phi=lambda t:float(np.interp(t,g_,PH))
# --- orbits, in coordinates squeezed to a circle (x/K)
P=[((x-CX)/K,y-CY) for x,y in H];o=sorted((i for i in range(n) if i!=me),key=lambda i:math.hypot(*P[i]))
R=[150,246,342,438];cap=[max(5,round(c*(n-1)/sum(R))) for c in R];cap[-1]+=n-1-sum(cap);print('rings',cap)
W_=[.27,.19,.145,.12];orb={};a=0
# who leaves when: the ones next to you.png go along with the drag, the rest in bursts on the beat
near=sorted((i for i in range(n) if i!=me),key=lambda i:math.dist(H[i],H[me]))[:7];bt=[b for b in BEATS if 71.5<b<74.0];W0={i:70.62+.1*k for k,i in enumerate(near)};rest=[i for i in o if i not in W0]
for k,i in enumerate(rest):q=(k/len(rest))**.62*len(bt);W0[i]=bt[int(q)]+(q%1)*.16
ph=np.linspace(0,2*math.pi,721);ln=np.r_[0,np.cumsum(np.hypot(np.diff(K*np.cos(ph)),np.diff(np.sin(ph))))]     # equal steps along the ellipse, not equal angles
T1=74.0
for j,c in enumerate(cap):
    I=sorted(o[a:a+c],key=lambda i:math.atan2(P[i][1],P[i][0]));m=len(I);best=None
    for z in range(m*4):
        L_=[(I[q],(((q+z/4)/m)%1)) for q in range(m)];e=0;out_=[]
        for i,f in L_:
            th=math.atan2(P[i][1],P[i][0]);d=(np.interp(f*ln[-1],ln,ph)-th-.25)%(2*math.pi)+.25;d-=2*math.pi*(d>5.2);e+=d*d;out_.append((i,f,d))
        if best is None or e<best[0]:best=(e,out_)
    for i,f,d in best[1]:orb[i]=(j,f,d,W0[i])
    a+=c
def place_at(i,t):
    j,f,d,t0=orb[i]
    if t<=t0:return H[i]
    x,y=P[i];r0=math.hypot(x,y);th=math.atan2(y,x);q=min(1,(t-t0)/(2.1 if t0<71.5 else 2.6));e=q*q*(3-2*q);s=W_[j]*(phi(t)-phi(T1))
    ff=(f+s/(2*math.pi))%1;goal=np.interp(ff*ln[-1],ln,ph);dd=(goal-th-(d+s)+math.pi)%(2*math.pi)-math.pi+d+s     # the same turn count as planned
    r=r0+(R[j]-r0)*e;a=th+dd*e;X,Y=carry(t-.07-.13*j)                          # the far ones are pulled along later
    return min(1880,max(40,X+K*r*math.cos(a))),min(984,max(30,Y+r*math.sin(a)))
def orbit(t):return[(H[me] if t<71.235 else (CX,CY) if t<D0 else carry(t)) if i==me else place_at(i,t) for i in range(n)]
class Orbit:
    def draw(s,t):
        if 70.6<t<81.34:ic.to(orbit(t));u.RedrawWindow(W.HWND(ic.h),None,None,0x101);time.sleep(.03);dwm.DwmFlush();dwm.DwmFlush()     # wait until Explorer has drawn the new places: otherwise every third frame repeats
s=Show(A,B);k=lambda t:1-lin(t,70.2,71.2) if t<80 else 0
s.add(Mark(),Calm(k),Orbit(),Sheep(mode=hush),Nag())
s.cursor([(A,1916,1062),(70.17,1916,1062),(70.42,hx+13,hy+18),(70.49,hx+5,hy+8),(70.55,hx+5,hy+8),(70.6,hx+2,hy+15),(71.08,CX+19,CY+24),(71.19,CX+5,CY+8),(71.27,CX+5,CY+8)])
drop=lambda x,y:(move(x+5,y+8),time.sleep(.05),_m(4),time.sleep(.2),ic.move(me,x,y))
s.at(70.51,lambda:(move(hx+5,hy+8),_m(2)),.05);s.at(71.24,lambda:drop(CX,CY),.2)
s.cursor([(71.9,CX+92,CY+66),(73.2,CX+104,CY+72),(74.8,CX+215,CY+30),(75.8,CX+186,CY+52),(76.36,CX+9,CY+13),(76.5,CX+5,CY+8)])
s.at(76.57,lambda:(move(CX+5,CY+8),_m(2)),.05);s.st.append((D0-.05,D1+.05))
for i in range(round((D1-D0)*60)+1):t=D0+i/60;x,y=carry(t);s.cursor([(t,x+5,y+8)])
s.at(D1+.1,lambda:drop(*DROP),.2);s.cursor([(D1+.12,DROP[0]+5,DROP[1]+8)])
# --- a free spot for the right click, between two rings
tc=79.65;Q=orbit(tc);x,y=max(((x,y) for x in range(DROP[0]+110,DROP[0]+420,6) for y in range(DROP[1]-40,DROP[1]+170,6)),key=lambda p:min(max(abs(p[0]-a),abs(p[1]-b-14)/1.05) for a,b in Q)-abs(p[0]-DROP[0]-200)*.02);print('click',x,y)
s.cursor([(78.95,DROP[0]+60,DROP[1]+48),(79.42,x-9,y+7),(79.55,x,y),(79.85,x,y)])
u.GetMenuItemRect.argtypes=[W.HWND,W.HMENU,W.UINT,C.c_void_p];u.GetMenuItemCount.argtypes=[W.HMENU];u.GetMenuStringW.argtypes=[W.HMENU,W.UINT,C.c_wchar_p,C.c_int,W.UINT]
def menu():
    move(x,y);_m(8);time.sleep(.05);_m(16);e=time.monotonic()+6
    while time.monotonic()<e and not(h:=u.FindWindowW('#32768',None)):time.sleep(.02)
    time.sleep(.5);m=u.SendMessageW(h,0x1E1,0,0);r=W.RECT()
    for i in range(u.GetMenuItemCount(m)):
        b=C.create_unicode_buffer(99);u.GetMenuStringW(m,i,b,99,0x400)
        if 'fresh' in b.value:u.GetMenuItemRect(None,m,i,C.byref(r));X,Y=r.left+70,(r.top+r.bottom)//2;print('refresh',X,Y);s.cur+=[(80.3,X+22,Y+34),(80.55,X,Y+3),(81.33,X+3,Y+2),(81.5,X+3,Y+2),(B+.1,X+3,Y+2)];return
    print('no refresh',m,b.value)
s.at(tc,menu,.05)
def refresh():
    _m(2);_m(4);time.sleep(.6);old=dict(zip(ic.names,H));ic.names=ic.list()                 # a refresh deals the list out in a new order
    ic.to([DROP if x=='you.png' else old[x] for x in ic.names]);time.sleep(.3)
s.at(81.35,refresh,.1)
for t,c in((72.4,'02:03'),(73.9,'02:08'),(75.4,'02:14'),(76.9,'02:19'),(78.4,'02:25'),(80.0,'02:31')):s.at(t,lambda c=c:clock(c,25))
time.sleep(6);s.run()
