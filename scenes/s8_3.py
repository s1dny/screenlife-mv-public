# choco=irfanview setup=
# 153.50-163.683 (frames 9210-9821): one question, answered; then everything the night had, as a heart; then none of it
from s8_3_lib import *
from s8_3_lib import _k,_m
T0=time.time();ic=desktop();clock('05:38',25);bigmsg(22)
# pictures: the folder sui filled all night
P=DESK+r'\someone like you';os.makedirs(P,exist_ok=True);src=sorted(glob.glob('assets/s8_3/ph/*.jpg'));random.Random(8).shuffle(src)
F=[P+r'\IMG_0432.jpg'];shutil.copy('assets/s8_3/IMG_0432.jpg',F[0])                    # you, hand in front of the lens
for f in src:shutil.copy(f,P);F.append(P+'\\'+os.path.basename(f))
NH=126;nf=len(F);CO=consoles(F);IM=viewers(F[1:NH+1],240,208);YW=viewers(F[:1],372,290)[0];NT=notes(notelist(40),30);AP=programs(F);FO=folders(6);noglom();NH=len(IM)
MB=boxes([(f'{nf-1} files checked, 0 found.\nTry again?','find_you.py',0x35)]*65);MW,MH=rect(MB[0])[2:];print('box',MW,MH,'pictures',NH)
CH=[h for h in web([(q,40+i*150,30+i*60,960,640) for i,q in enumerate(json.load(open('assets/s8_3/web.json')))]) if h]
paper('assets/wall_dawn.jpg');paper('assets/wall.jpg')
ALL=[YW,*IM,*NT,*MB,*CO.values(),*AP.values(),*FO,*CH];strays(set(ALL));print('ready',time.time()-T0,len(ALL),flush=True)
s=Show(9210/60,9821/60);at=s.at;kick=lambda t:feat('kick',t);mk=Mark();fr=lambda n:n/60
def grid(hs,cols,rows,w,h):
    alloff()
    for i,q in enumerate(hs[:cols*rows]):size(q,i%cols*w,i//cols*h,w,h);Set.at[q]=(i%cols*w,i//cols*h);Set.on.add(q);show(q)
    if hs is CH:time.sleep(2)                                                 # let the pages draw at their new size
# 1. silence: the question
bx,by=960-MW//2,420;_w,_b=W.RECT(),W.RECT();u.GetDlgItem.restype=W.HWND;u.GetWindowRect(MB[0],C.byref(_w));u.GetWindowRect(W.HWND(u.GetDlgItem(W.HWND(MB[0]),4)),C.byref(_b));BX,BY=(_b.left+_b.right)//2-_w.left-7,(_b.top+_b.bottom)//2-_w.top;rx,ry=bx+BX,by+BY;print('retry',BX,BY)      # the middle of Retry
at(fr(9210),lambda:(put(MB[0],bx,by),front(MB[0])),.3)
# 2. Try again, try again, try again: every click brings the next one, all over the screen
def liss(p):return 960+690*math.sin(p*2*math.pi*1.02)*(.2+.8*p)+(rx-960)*(1-p),500+330*math.sin(p*4*math.pi)*(.3+.7*p)+(ry-500)*(1-p)
ta,tb=B(38)+.02,155.78
for i,h in enumerate(MB[1:]):
    p=(i+1)/(len(MB)-1);x,y=liss(p);at(ta+(tb-ta)*p**.85,lambda h=h,x=x,y=y:put(h,min(1920-MW,max(0,x-BX)),max(0,min(1040-MH,y-BY))),.015)
s.click(154.50,rx,ry);at(154.53,lambda:off(MB[0]),.1)
# 3. silence: nothing
at(155.80,lambda:(alloff(),clock('05:46',25)),.4)
# 4. the wall of pictures slides, a step a beat, rows against each other; other pictures after two beats
COL,ROW,gw,gh=10,5,240,208
def wall_(t):
    k=max(0,(t-B(43))/(B(44)-B(43)));q=math.floor(k)+ease(min(1,(k%1)/.6));hs=IM[:50] if k<2 else IM[50:100]
    for i,h in enumerate(hs):r_,c=divmod(i,COL);d=1 if r_%2 else -1;put(h,((c+d*q)%COL-1)*gw,r_*gh)
at(B(43),lambda:wall_(B(43)),.4);at(B(45),lambda:(off(*IM[:50]),wall_(B(45)+.001)),.3)
# 5. one kind of window at a time, edge to edge
at(B(47),lambda:(grid([*CO.values()],4,2,480,520),paper('assets/wall_dawn.jpg'),mk.paper('assets/wall_dawn.jpg')),1.2)
at(B(47.5),lambda:grid(CH,3,2,640,520),1.5)
at(B(48),lambda:grid(NT,8,5,240,208),.8);at(B(48.5),lambda:inv(1),.05)
# 6. Magnifier: against one picture, then out: it is in the middle of all the rest
def heap(seed,boxes_=14,notes_=10):
    """everything, big things under small ones, the picture of you on top"""
    r=random.Random(seed);alloff()
    for hs,a,b,c,d in((FO,-60,1300,-10,500),(CH,-120,1350,-10,560),([*AP.values()],-40,1300,-10,520),([*CO.values()],-60,1480,0,560)):
        for i in r.sample(range(len(hs)),len(hs)):put(hs[i],r.uniform(a,b),r.uniform(c,d),True)
    small=[*IM,*NT[:notes_],*MB[1:1+boxes_]]                                 # shuffled, so that Task View is a mixture too
    for h in r.sample(small,len(small)):put(h,r.uniform(-60,1740 if h in IM else 1560),r.uniform(-10,850),True)
    put(YW,960-186,520-145,True);HOME.clear()
def z(t):
    k=(t-B(49))/(B(51)-B(49));L=[14,5.5,2.2,1];i=min(2,int(k*3.2));e=ease(min(1,max(0,(k*3.2-i-.35)/.6)));zoom(max(1,L[i]*(L[i+1]/L[i])**e),996,566)
at(B(49),lambda:(inv(0),heap(5,8,8),front(YW),z(B(49)),clock('05:57',25)),1.2)
def switcher(h,*k):
    """Ctrl+Alt+Tab or Win+Tab, again until it is really open: sometimes the keys reach a window instead"""
    for _ in range(4):
        front(h);time.sleep(.3);key(*k);time.sleep(1.4)
        if u.GetForegroundWindow() not in set(ALL):return
        print('SWITCHER again',k)
at(B(51),lambda:(zoom(1),time.sleep(.5),switcher(YW,0x5B,9)),.3)
for q in(51.25,51.5,51.75):at(B(q),lambda:(_m(0x800,-240),time.sleep(.6)),.1)
def tv(v,p):
    """the runner's 'Test Mode' line of the wallpaper, only where no thumbnail is; the scroll bar goes on"""
    q=v[955:978,1600:1920].astype(float);k=(q.mean((0,2))<62)&((v[1008:1038,1600:1920].mean(2)>120).mean(0)<.55)
    if k.any():v[980:1040,1600:1920][:,k]=(q[:,k].mean((0,1))).astype(np.uint8)
    v[980:1040,1850:1880]=v[979,1850:1880]
s.post(B(51),B(52),tv)
# 7. a UFO over the flock, and it drags every picture there is behind it, like a window that hangs
def under(on):crowd.l.below=on;crowd.l.z()
def clear():
    key(27);time.sleep(.8);alloff()
    for h in IM:size(h,0,0,172,160)                                          # the size they need next, while nobody looks
    time.sleep(1.5)
at(B(52),clear,.4)
ua,ub=B(52)+.03,B(54)-.03
def way(p):return 960-850*math.cos(p*3*math.pi),190+430*p+95*math.sin(p*6*math.pi)     # there, back, and there again, lower each time
def tow(t):
    m=min(NH,int(NH*min(1,(t-ua)/(ub-ua)))+1)
    for i in range(m):
        if IM[i] not in Set.on:x,y=way(i/NH);put(IM[i],x-86,y,True)
# 8. all of it at once, in the high contrast theme; then the pictures find their places
def heart(n,cx=960,cy=440,kx=38,ky=30.5,dy=84,hole=(130,90)):
    """n places: rows from edge to edge of a heart, so that the outline is exact"""
    Q=[(cx+kx*16*math.sin(a)**3,cy-ky*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in [i*math.pi/400 for i in range(800)]];m=Image.new('1',(1920,1080));ImageDraw.Draw(m).polygon(Q,fill=1);m=np.asarray(m)
    y0=min(y for _,y in Q)+16;y1=max(y for _,y in Q)-6;R=round((y1-y0)/dy)
    def g_(d):
        o=[]
        for k in range(R+1):
            y=y0+(y1-y0)*k/R;x=np.flatnonzero(m[int(y)]);c=np.flatnonzero(np.diff(x)>1)
            for q in np.split(x,c+1):
                if len(c):q=q[:-64] if q[0]<cx else q[64:]                      # keeps the notch open
                w=q[-1]-q[0];j=max(1,round(w/d)+1) if w>40 else 1
                for i in range(j):
                    X=q[0]+w*(i/(j-1) if j>1 else .5)
                    if not(abs(X-cx)<hole[0] and abs(y-cy-28)<hole[1]):o.append((float(X),y))
        return o
    d=240
    while len(g_(d))<n:d-=.5
    return g_(d)
NS=NH//2;HP=heart(NS);HP=[q for i,q in enumerate(HP) if i not in {int((k+.5)*len(HP)/(len(HP)-NS)) for k in range(len(HP)-NS)}];HP+=[(x+9,y+9) for x,y in HP]      # two deep: behind every picture another one
IW,IH=172,160;CX,CY=960,468;FROM={}
def all_():
    heap(77,20,16);under(True);mk.l.show(0,0,1,1);contrast(1)
at(B(54),all_,.6)
def fly0():
    contrast(0,'assets/wall_dawn.jpg');mk.l.show();off(*[h for h in Set.on if h not in IM and h!=YW])
    for h in IM:size(h,*Set.at[h],IW,IH);FROM[h]=(Set.at[h][0]+IW/2,Set.at[h][1]+IH/2)
    for h in IM[NS:][::-1]+IM[:NS][::-1]:show(h)                                # upper rows in front, so the pictures show and not the title bars
    FROM[YW]=(960,520);show(YW);HOME.clear()
    for d in(6,0):[size(h,*Set.at[h],IW+d,IH+d) for h in IM];time.sleep(1.2)      # IrfanView fits the picture again
at(B(55),fly0,.5)
def fly(t):
    k=1+.07*kick(t)*(1 if t>B(56.2) else 0)
    for i,h in enumerate([*IM,YW]):
        if h not in Set.on:continue
        x,y=(CX,CY) if h==YW else HP[i];a=B(55)+.02+(i%16)/16*.12;e=ease(min(1,max(0,(t-a)/(B(56.2)-B(55)-.15))));w,g=(372,290) if h==YW else (IW,IH)
        X,Y=FROM[h];x,y=X+(x-X)*e,Y+(y-Y)*e;put(h,CX+(x-CX)*k-w/2,CY+(y-CY)*k-g/2)
# 9. closed one by one, faster every beat, from the outside in, you last
def depth(i):
    """rings from the edge of the heart inwards, each one clockwise from the notch"""
    x,y=HP[i];a=math.atan2(x-CX,-(y-CY))%(2*math.pi);R=max(math.hypot(X-CX,Y-CY) for X,Y in HP if abs((math.atan2(X-CX,-(Y-CY))-a+math.pi)%(2*math.pi)-math.pi)<.3);return int((1-math.hypot(x-CX,y-CY)/R)/.2),a
ORD=sorted(range(NH),key=lambda i:(depth(i%NS),i//NS));TC=[]
for i in range(NH):b=5.5*(i/NH)**.5;g_=4 if b<1 else 8 if b<3 else 60;TC.append(B(57+math.floor(b*g_+.01)/g_))      # on quarters of a beat, then eighths, then every frame
TY=fr(9817);N0=[0]
def shut(t):
    while N0[0]<NH and TC[N0[0]]<=t+1e-6:off(IM[ORD[N0[0]]]);N0[0]+=1
at(TY,lambda:(alloff(),front(u.FindWindowW('Progman',None))),.2);at(B(60),lambda:clock('06:04',25))
# the hand
cx_=lambda i:(HP[ORD[i]][0]+IW/2-22,HP[ORD[i]][1]-IH/2+15)                    # the X of picture i in closing order
s.cursor([(fr(9210),1180,760),(153.9,rx+86,ry+4),(154.2,rx+80,ry+2),(154.45,rx,ry),(154.56,rx,ry)]+[(ta+(tb-ta)*(k/30)**.85,*liss(k/30)) for k in range(1,31)]+[(156.0,1290,640),(156.4,1290,640),(157.3,820,420),(158.1,1240,610),(B(49),962,556),(B(51),962,556),(B(51.3),1240,520),(B(52),1250,560),(B(54),1120,640),(B(55),1010,560),(B(56.2),1330,250),(B(57)-.05,*cx_(0)),(B(57)+.05,*cx_(0))])
for i in range(1,NH):
    if TC[i]-TC[i-1]>.03 and (i<24 or i%3==0):s.cursor([(TC[i]-.01,*cx_(i))])
yx=(CX+186-22,CY-145+15);s.cursor([(TY-.05,*yx),(TY+.03,*yx),(fr(9821),yx[0]+3,yx[1]+5)])
def left(t):
    if t<TC[0]:return flock(t) if t<153.5 else min(200,int(flock(153.5)+(t-153.5)*17.5))      # goes on from s8_2
    return max(1,int(200*(1-min(1,(t-TC[0])/(162.7-TC[0]))**2)))                 # gone before the last windows are
crowd=Sheep(left);up=lambda t:way(min(1,max(0,(t-ua)/(ub-ua))));crowd.put(B(52),B(54),lambda t:up(t)[0]-32,lambda t:up(t)[1]-46,[162,163,164,165],8)
solo=Sheep(lambda t:1,mode=lambda t,i:'look' if 155.7<t<156.2 else 'sit')
s.add(Nag(),Herds(crowd,solo,[(fr(9210),154.545),(155.80,156.35)]),mk,Each(B(43)+.01,B(47)-.005,wall_),Each(B(49)+.005,B(51)-.005,z),Each(ua,B(54)-.005,tow),Each(B(54)+.05,B(55)-.005,lambda t:shake8(list(Set.on),t,kick(t),30)),Each(B(55)+.005,TY-.005,fly),Each(B(57)-.001,TY-.005,shut))
s.run();inv(0);zoom(1)
