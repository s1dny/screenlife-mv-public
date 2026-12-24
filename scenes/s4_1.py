# choco=dosbox
# (62.85-70.15) sui draws you from memory in Paint, colours you in, loses you; writes you in Minesweeper flags; asks Dr. Sbaitso; Solitaire says well done
import sys;sys.path.insert(0,'scenes')
from lib import *
from lib import _m,_k
import zipfile,s4_1_draw as D
from s4_1_sb import Doctor
A,B=3771/60,4209/60;GD=r'C:\Users\sui\Games';os.makedirs('out',exist_ok=True)
nt=C.WinDLL('ntdll');k32.OpenProcess.restype=W.HANDLE;nt.NtSuspendProcess.argtypes=nt.NtResumeProcess.argtypes=[W.HANDLE];u.ClientToScreen.argtypes=[W.HWND,C.c_void_p]
def sk(*v):
    for x in v:_k(x,u.MapVirtualKeyW(x,0),0)
    for x in v[::-1]:_k(x,u.MapVirtualKeyW(x,0),2)
def say(t,d=.06):
    for c in t:ch(c);time.sleep(d)
def unzip(n):
    to=GD+'\\'+n;os.makedirs(to,exist_ok=True);z=zipfile.ZipFile(f'assets/s4_1/{n}.zip')
    for i in z.infolist():
        if not i.is_dir():open(to+'\\'+os.path.basename(i.filename),'wb').write(z.read(i))
    return to
def proc(h):p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));return k32.OpenProcess(0x1F0FFF,False,p.value)
def client(h):p=W.POINT(0,0);u.ClientToScreen(h,C.byref(p));return p.x,p.y
def raise_(h):u.SetWindowPos(h,0,0,0,0,0,0x43);front(h)
class Slow:
    """from start on the program gets k/60 s to run per video frame, so its animation has one speed on any machine"""
    def __init__(s,h,k):s.p,s.k,s.on=proc(h),k,False
    def start(s):nt.NtSuspendProcess(s.p);s.on=True
    def stop(s):s.on and nt.NtResumeProcess(s.p);s.on=False
    def draw(s,t):
        if s.on:nt.NtResumeProcess(s.p);time.sleep(s.k/60);nt.NtSuspendProcess(s.p)
ic=desktop();clock('01:25',25)
# --- Dr. Sbaitso (Creative Labs 1992), a while into the conversation
dr=Doctor(634,140);sb=dr.h;dr.say('sui',4);WANT='PERHAPS IN YOUR FANTASIES'
for q in('hi','i cant sleep','its christmas'):print(q,'|',dr.say(q))
ASK=['are you a real doctor','are you there','are you busy','are you mad at me','are you awake','are you tired too','are you listening','are you ok','are you coming back','are you sure','are you new','are you asleep']*3
def lead():
    """his answers to 'are you ...' come in a fixed order: talk until the one before WANT"""
    while ASK:
        q=ASK.pop(0);r=dr.say(q);print(q,'|',r)
        if 'WOULD YOU BE GLAD IF I WERE NOT' in r:return
lead()
def answer():
    ch('\n');time.sleep(1.6);Q='are you someone like you'
    for _ in range(4):
        x=''.join(dr.screen()).split('>');r=' '.join(x[-2].split());print('ANSWER',r)
        if WANT in r:return
        front(sb);lead();dr.say(Q)                                             # he was not listening: ask again off camera
alpha(sb,0);put=lambda:u.SetWindowPos(sb,None,634,140,0,0,0x15);put()              # DOSBox centres itself again after its first screen
# --- Solitaire (XP), half a game nobody is playing
c=unzip('winxp_msgames').replace('/','\\');so=app([c+'\\sol.exe'],'Solitaire',760,250,1080,760,cwd=c);x,y=client(so)
for _ in range(4):click(x+40,y+50);time.sleep(.3)
slow=Slow(so,5)
# --- Minesweeper (XP): 'yo' is flagged already, the u is still to do
GW,GH=30,16
for n,v in dict(Difficulty=3,Width=GW,Height=GH,Mines=47,Mark=0,Sound=0,Color=1,Tick=0,Menu=0,AlreadyPlayed=1,Xpos=236,Ypos=214,Time1=71,Time2=243,Time3=999).items():reg(r'Software\Microsoft\winmine',n,v)
for n in(1,2,3):reg(r'Software\Microsoft\winmine',f'Name{n}','sui' if n<3 else 'Anonymous',1)
shutil.copy('assets/s4_1/winmine.exe',GD);mi=app([GD+'\\winmine.exe'],'Minesweeper');mx,my=client(mi);mp=proc(mi);print('mines',mx,my,[z[3] for z in wins() if z[0]==mi])
GL=dict(y='X...X X...X X...X X...X X...X .XXXX ....X ....X .XXX.',o='.XXX. X...X X...X X...X X...X .XXX.',u='X...X X...X X...X X...X X...X .XXXX')
cells=lambda ch_,c0:[(c0+j,3+i) for i,r in enumerate(GL[ch_].split()) for j,q in enumerate(r) if q=='X']
Y_,O_=cells('y',5),cells('o',12);U_=[(19,3+i) for i in range(5)]+[(20+i,8) for i in range(4)]+[(23,7-i) for i in range(5)];ALL=set(Y_+O_+U_);print('flags',len(ALL))
px=lambda c,r:(mx+12+16*c+8,my+55+16*r+8)
def board():
    b=C.create_string_buffer(32*(GH+2));k32.ReadProcessMemory(mp,C.c_void_p(0x1005340),b,len(b),None);return[[b.raw[32*(r+1)+c+1]>>7 for c in range(GW)] for r in range(GH)]
def flood(M,c,r):
    nb=lambda c,r:[(a,b) for a in(c-1,c,c+1) for b in(r-1,r,r+1) if (a,b)!=(c,r) and 0<=a<GW and 0<=b<GH];S={(c,r)};Q=[(c,r)]
    while Q:
        p=Q.pop()
        if any(M[b][a] for a,b in nb(*p)):continue
        for q in nb(*p):
            if q not in S and q not in ALL:S.add(q);Q.append(q)
    return S
front(mi);best=0
for z in range(400):
    M=board();bad=sum(M[r][c] for c,r in ALL);free=[(c,r) for c in range(3,28) for r in range(2,15) if (c,r) not in ALL and not M[r][c]]
    F={p:flood(M,*p) for p in free};p1=max(F,key=lambda p:len(F[p])+(p[0]>19)*3+p[1]*.1);k=len(F[p1]);mine=[(c,r) for r in range(2,GH) for c in range(8,GW-1) if M[r][c] and (c,r) not in ALL]
    if mine and bad<=(1 if z<200 else 2) and (100 if z<300 else 60)<=k<=180:break
    sk(0x71);time.sleep(.02)
p2=min(mine,key=lambda p:abs(math.dist(p,p1)-6));print('board after',z,'games: letters on mines',bad,'opens',k,p1,p2)
def flag(c,r):move(*px(c,r));_m(8);_m(16)
for q in Y_+O_:flag(*q);time.sleep(.03)
alpha(mi,0)
# --- Paint
p=r'C:\Users\sui\Pictures\you';os.makedirs(p,exist_ok=True);p+='\\you.png';Image.new('RGB',(1152,648),'white').save(p)
WX,WY=96,34;pa=app(['mspaint',p],'MSPaintApp',WX,WY,1240,880);time.sleep(1);front(pa);X,Y=WX+6,WY+152
for _ in range(2):sk(0x11,0x6B);time.sleep(.1)
from PIL import ImageGrab
a=np.asarray(ImageGrab.grab().convert('RGB')).min(2);print('canvas',[a[Y+20,X+i] for i in(-4,-1,0,1,1150,1152)],[a[Y+i,X+20] for i in(-4,-1,0,1,646,648)])
s=Show(A,B);s.add(Mark(),Visualizer(),slow,Sheep(),Nag())
def pen(t0,t1,pts,sub=5,w=.022):
    """hold the button and go along pts, slower at both ends; every step waits until Paint has read it"""
    P=np.array(pts)+(X,Y);m=len(P)-1;n=max(1,round((t1-t0)*60));e=lambda p:.35*p+.65*p*p*(3-2*p);q=lambda p:(float(np.interp(e(p)*m,range(m+1),P[:,0])),float(np.interp(e(p)*m,range(m+1),P[:,1])));o=[0]
    s.at(t0,lambda:(move(q(0)[0]+1,q(0)[1]),time.sleep(.06),move(*q(0)),time.sleep(.09),_m(2),time.sleep(.05)),.01)
    def f(p):
        k=round(p*n)*sub
        while o[0]<k:o[0]+=1;move(*q(o[0]/(n*sub)));time.sleep(w)
    s.tween(t0,t1,f);s.at(t1+.012,lambda:(time.sleep(.05),_m(4),time.sleep(.05)),.03)
    for i in range(n+1):s.cur.append((t0+i/60,*q(i/n)))
    s.st.append((t0-.02,t1+.02))
s.cur.append((A,X+500,Y+190))
for (a,b),z in zip(((62.89,63.17),(63.2,63.5),(63.53,63.74),(63.82,63.92),(63.95,64.04),(64.07,64.12),(64.15,64.24),(64.27,64.31),(64.335,64.375),(64.42,64.45)),D.FACE):pen(round(a*60)/60,round(b*60)/60,z)
def tap(t,x,y,dx=3,dy=2):s.cur+=[(t-.03,x+dx,y+dy),(t,x,y),(t+.035,x,y)];s.at(t,lambda:(move(x,y),time.sleep(.12),_m(2),time.sleep(.06),_m(4),time.sleep(.35)),.05)
BU,RO,BR=(WX+269,WY+78),(WX+830,WY+91),(WX+808,WY+91);f=lambda x,y:(X+D.O[0]+x,Y+D.O[1]+y)
tap(64.55,*BU);tap(64.68,*RO);tap(64.85,*f(62,62));tap(65.06,*BR);tap(65.4,*f(-132,10),dx=-9,dy=5)
s.cur+=[(65.62,*f(-120,24)),(65.75,*f(-20,60))]
for i in range(13):s.at(65.76+i/36,lambda:sk(0x11,0x5A),.05)
# --- you, in flags
s.open(66.12,mi,d=.06).at(66.13,lambda:clock('01:34',25))
for i,q in enumerate(U_):
    t=66.2+i*.0572;s.cur.append((t,*px(*q)));s.at(t,lambda q=q:flag(*q),.02)
t=66.2+14*.0572
a,b=px(*p1);tap(67.1,a,b);a,b=px(*p2);tap(67.22+.0913,a,b)
# --- the doctor
s.at(67.62,put).open(67.63,sb,d=.05).at(67.64,lambda:clock('01:46',25));s.cur+=[(67.5,a+6,b+4),(67.95,1500,560),(69.3,1530,585)]
s.type('are you someone like you',67.7,68.24).at(68.32,answer,.1)
# --- well done
def won():clock('01:55',25);raise_(so);sk(0x12,0x10,ord('2'));time.sleep(.08);slow.start()
s.at(69.42,won,.02).at(B-.01,slow.stop);s.cur+=[(69.44,1535,590),(69.75,1420,900),(70.08,1916,1062),(B,1916,1062)]
front(so);raise_(pa);move(X+500,Y+190);time.sleep(4);s.run();slow.stop()
