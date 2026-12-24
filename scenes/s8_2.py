# choco=irfanview setup=
# 144.70-153.50: consoles, a smear in Paint, the pictures pour out, Alt+Tab, Task View, notepads
from s8_lib import *
from s8_lib import _k,_m
T0=time.time();ic=desktop();clock('05:19',25);bigmsg()
F=photos(96);w_=wide(F[1:]);F=[F[0],w_[0],*[f for f in F[1:] if f not in(w_[0],w_[1])][:78],w_[1],*F[-15:]];CO=consoles(F);IM=viewers(F[1:81],320,250,own=True);NT=notes(notelist(42),40);AP=programs(F);FO=folders(4);noglom()
im=ImageOps.fit(Image.open('assets/s8/you.jpg').convert('RGB'),(300,225));im.save('p.png');Image.new('RGB',(1880,850),'white').save('Untitled.png')
subprocess.run(['powershell','-STA','-NoProfile','-c',"Add-Type -A System.Windows.Forms,System.Drawing;[Windows.Forms.Clipboard]::SetImage([Drawing.Image]::FromFile((Resolve-Path p.png)))"])
PT=app('mspaint.exe "'+os.path.abspath('Untitled.png')+'"','Untitled',0,0,1920,1040);time.sleep(1);cv=[]
def en(h,l):
    c=C.create_unicode_buffer(99);u.GetClassNameW(h,c,99);r=W.RECT();u.GetWindowRect(h,C.byref(r));cv.append((c.value,r.left,r.top,r.right-r.left,r.bottom-r.top));return True
u.EnumChildWindows(PT,C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)(en),0);print(cv);hide(PT);PX,PY=5,149
WH={h:rect(h)[2:] for h in IM}
ALL=[*CO.values(),*IM,*NT,*AP.values(),*FO,PT];strays(set(ALL));print('ready',time.time()-T0,len(ALL),flush=True)
s=Show(144.7,153.5);at=s.at
place_=lambda h:lambda:(put(h,*Set.at[h],True),front(h))
for h,b in zip([CO.get(n) for n in('find','http','ping','tree','robo','net','hexd','dirs')],(11.05,12,13,13.5,14,14.5,14.75,15)):h and at(max(144.7,B(b)),place_(h),.06)
if FO:Set.at[FO[0]]=(480,200);at(B(15.5),place_(FO[0]),.2)
# Paint: paste, then Shift-drag
def paste():put(PT,0,0,True);front(PT);time.sleep(.3);key(17,ord('V'));time.sleep(.5)
at(B(16),paste,.2)
gx,gy=150,110;G=[]
def path(p):
    """one bounce after another, like the cards at the end of solitaire"""
    q=p*3.2;x=1560*abs((q/1.6+1)%2-1);y=600*(1-abs(math.cos(q*math.pi*1.15))*(1-.17*q));return PX+gx+x,PY+gy+min(600,max(0,y))
t1,t2=B(16)+.16,B(20)-.04;N=int((t2-t1)*60)
def down():move(PX+gx,PY+gy);time.sleep(.1);_k(16,u.MapVirtualKeyW(16,0),0);time.sleep(.05);_m(2);time.sleep(.05)
at(t1,down,.1);at(t2,lambda:(_m(4),_k(16,u.MapVirtualKeyW(16,0),2)),.05)
def swipe(t):
    for j in(0,.5):move(*path(min(1,max(0,(t+j/60-t1)/(t2-t1)))));time.sleep(.012)
# the pictures pour
P=[]
for c in range(4):
    x,y=[(30,30),(1590,40),(1500,520),(120,640)][c];vx,vy=[(86,-10),(-82,6),(-74,-64),(80,-70)][c]
    for k in range(20):
        P.append((x,y));x+=vx;y+=vy;vy+=11
        if y>800:y=800;vy*=-.84
        if x<-40 or x>1660:vx=-vx;x=min(max(x,-40),1660)
P=[P[c*20+k] for c in range(4) for k in range(20)]
a,b=B(20),B(25.6)
for i,h in enumerate(IM):at(a+(b-a)*(i/len(IM))**.8,lambda h=h,p=P[i%80]:put(h,*p),.012)
at(B(20),lambda:off(PT),.1)
def tl(n):h=IM[:n];off(*IM[n:],*[x for x in Set.on if x not in IM]);tile(h,(0,0,1920,1040));adopt(h);time.sleep(1.2)
at(B(26),lambda:(off(*CO.values(),*FO),cascade(IM,(0,0,1900,1040)),adopt(IM),time.sleep(1.5)),.3);at(B(26.5),lambda:tl(42),.3)
# Alt+Tab, then the whole wall
def switcher(h,*k):
    """Ctrl+Alt+Tab or Win+Tab, again until it is really open: sometimes the keys reach a window instead"""
    for _ in range(4):
        front(h);time.sleep(.3);key(*k);time.sleep(1.4)
        if u.GetForegroundWindow() not in set(ALL):return
        print('SWITCHER again',k)
def tv(v,p):
    """the runner's 'Test Mode' line of the wallpaper, only where no thumbnail is; the scroll bar goes on"""
    q=v[955:978,1600:1920].astype(float);k=(q.mean((0,2))<62)&((v[1008:1038,1600:1920].mean(2)>120).mean(0)<.55)
    if k.any():v[980:1040,1600:1920][:,k]=(q[:,k].mean((0,1))).astype(np.uint8)
    v[980:1040,1850:1880]=v[979,1850:1880]
everything=lambda:([(size(h,0,0,560,330),Set.at.pop(h,None)) for h in NT[:5]],[put(h,*Set.at[h]) for h in [*AP.values(),*CO.values()]],mess([*NT[:5],*FO,*IM[:26]],4,top=1))
at(B(27),lambda:(everything(),time.sleep(1.5),switcher(IM[0],17,18,9)),.2)
for q in(27.5,28,28.25,28.5,28.75):at(B(q),lambda q=q:(key(0x27) if q<28.5 else key(0x28),time.sleep(.15)),.1)
at(B(29),lambda:(key(27),time.sleep(.6),switcher(IM[0],0x5B,9)),.3)
for q in(29.5,30,30.25,30.5,30.75):at(B(q),lambda:(key(0x28),key(0x28),time.sleep(.35)),.1)
s.post(B(29),B(31),tv)
# notepads all over it
def nt():
    key(27);time.sleep(.7);alloff();[put(h,(i//7)*320,(i%7)*148) for i,h in enumerate(NT)];tile(NT,(0,0,1920,1040));time.sleep(1);adopt(NT);HOME.clear()
at(B(31),nt,.3)
kick=lambda t:feat('kick',t)
at(B(31.5),lambda:inv(1),.05);at(152.40,lambda:(inv(0),alloff(),clock('05:31',25),put(NT[-1],770,420),front(NT[-1])),.3)
def back():
    mess([*NT,*AP.values(),*CO.values(),*FO],9)
    for i,h in enumerate(IM):r=random.Random(i*5+2);size(h,0,0,*WH[h]);Set.at.pop(h,None);put(h,r.uniform(-60,1660),r.uniform(-10,820),i%3>0)
    show(NT[-1]);HOME.clear();time.sleep(1.2)
at(152.70,lambda:(back(),contrast(1)),.5);at(B(34),lambda:inv(1),.05);at(B(34.5),lambda:inv(0),.05)
at(153.4999-1/60,lambda:0)
s.cursor([(144.7,700,300),(145.0,1300,180),(145.5,1500,560),(146.1,700,600),(B(16),300,420),(t1-.02,PX+gx,PY+gy)]);
s.cursor([(t1+k/60,*path(k/N)) for k in range(N+1)])
s.cursor([(B(20)+.2,900,600),(148.9,1500,300),(150.1,760,480),(151.2,980,620),(152.4,1010,560),(152.7,1010,560),(153.1,1300,300),(153.5,1100,520)])
crowd=Sheep();solo=Sheep(lambda t:1,mode=lambda t,i:'sit')
s.add(Herds(crowd,solo,[(152.40,152.70)]),Mark(),Each(t1+.02,t2,swipe),Each(B(31)+.05,152.40,lambda t:shake8(NT,t,kick(t))),Each(B(33)+.02,153.5,lambda t:shake8(list(Set.on),t,kick(t),14)))
s.run();inv(0)
