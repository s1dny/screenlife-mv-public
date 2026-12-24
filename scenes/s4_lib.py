"""s4 (62.85-83.0): shared preparation"""
import sys;sys.path.insert(0,'.')
from lib import *
from lib import _m,_k
import zipfile
S4=r'C:\Users\sui\Games'
def unzip(n,to):
    os.makedirs(to,exist_ok=True)
    for i in zipfile.ZipFile('assets/s4/'+n).infolist():
        if not i.is_dir():open(to+'\\'+os.path.basename(i.filename),'wb').write(zipfile.ZipFile('assets/s4/'+n).read(i))
def sk(*v):
    for x in v:_k(x,u.MapVirtualKeyW(x,0),0)
    for x in v[::-1]:_k(x,u.MapVirtualKeyW(x,0),2)
def say(t,d=.03):
    for c in t:ch(c);time.sleep(d)
nt=C.WinDLL('ntdll');k32.OpenProcess.restype=W.HANDLE;nt.NtSuspendProcess.argtypes=nt.NtResumeProcess.argtypes=[W.HANDLE]
class Slow:
    """a real program allowed to run k/60 s per video frame between start and stop, so its own clock matches the film's"""
    def __init__(s,h,k=1.):p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));s.p=k32.OpenProcess(0x1F0FFF,False,p.value);s.k,s.on=k,False
    def start(s):nt.NtSuspendProcess(s.p);s.on=True
    def stop(s):
        if s.on:nt.NtResumeProcess(s.p);s.on=False
    def draw(s,t):
        if s.on:nt.NtResumeProcess(s.p);e=time.perf_counter()+s.k/60;time.sleep(max(0,s.k/60-.002));[0 for _ in iter(lambda:time.perf_counter()<e,False)];nt.NtSuspendProcess(s.p)
def sol(x,y,w,h):
    unzip('winxp_msgames.zip',S4+'\\mscards');a=app([S4+r'\mscards\sol.exe'],'Solitaire',x,y,w,h,cwd=S4+'\\mscards');return a
def sbaitso(x,y,w,h,name='sui'):
    d=S4+'\\SBAITSO';unzip('SBAITSO.zip',d);open(d+'\\s.conf','w').write(f'[sdl]\noutput=ddraw\nwindowresolution={w}x{h-31}\nautolock=false\n[render]\naspect=false\nscaler=normal2x\n[mixer]\nnosound=true\n[sblaster]\nsbtype=sb16\n[cpu]\ncycles=12000\n[autoexec]\nmount c "{d}"\nc:\nSBAITSO2\n')
    import glob;e=(glob.glob(r'C:\Program Files*\DOSBox*\DOSBox.exe')+['?'])[0];return app([e,'-noconsole','-conf',d+'\\s.conf'],'DOSBox',cwd=d)
def cdp(port):
    import urllib.request,websocket
    tab=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page'][0];ws=websocket.create_connection(tab['webSocketDebuggerUrl'],timeout=60);n=[0]
    def f(m,**p):
        n[0]+=1;ws.send(json.dumps(dict(id=n[0],method=m,params=p)))
        while 1:
            r=json.loads(ws.recv())
            if r.get('id')==n[0]:return r.get('result')
    f.js=lambda e:f('Runtime.evaluate',expression=e,awaitPromise=True,returnByValue=True)['result'].get('value');return f
class Calm(Visualizer):
    """the visualiser goes quiet between a and b: k(t) = 1 visible .. 0 gone"""
    def __init__(s,k,**a):super().__init__(**a);s.k=k;s.full=s.l.px[153:].copy()
    def draw(s,t):
        q=s.k(t);n=64;p=s.w/n;s.l.px[:]=0
        if q>.004:
            v=(s.full.view(np.uint8).reshape(*s.full.shape,4)*q).astype(np.uint8);s.l.px[153:]=v.view(np.uint32)[...,0];c=int(255*q)
            for i in range(n):h=2+band(t,i)*150;s.l.px[int(152-h):153,int(i*p):int(i*p+p-6)+1]=c*0x1010101
        s.l.show()
DROP=(1040,446)                                                              # where you.png is put down for good
lin=lambda t,a,b:min(1,max(0,(t-a)/(b-a)))
def hush(t,i):
    """what the sheep do in the breakdown: look up, sit, fall asleep one by one; the beat at 81.85 makes them run"""
    if t<71.6 or t>=83:return None
    if t>=81.85:return 'run'
    return None if t<72.3+i*.25 else 'look' if t<74.2+i*.3 else 'sit' if t<76+i*.35 else 'sleep'
def clean_menu():
    """the desktop's right click menu without the programmer's tools of the rented PC"""
    for a in(r'Directory\Background\shell',r'Directory\Background\shellex\ContextMenuHandlers',r'DesktopBackground\Shell'):
        for root in(r'HKLM\SOFTWARE\Classes',r'HKCU\Software\Classes'):
            r=subprocess.run(['reg','query',root+'\\'+a],capture_output=True,text=True).stdout.split('\n')
            for k in r:
                k=k.strip();n=k.rsplit('\\',1)[-1]
                if '\\'+a.lower()+'\\' in k.lower() and re.search('svn|tortoise|git|code|visual|powershell|cmd|wsl|azure|terminal',n,re.I):print('menu -',n);subprocess.run(['reg','delete',k,'/f'],capture_output=True)
# --- Paint
def paint(name,x,y,w,h,cw=1400,chh=800,thick=0):
    """real Paint with an empty canvas; returns (window, canvas x, canvas y on screen)"""
    d=r'C:\Users\sui\Pictures\you';os.makedirs(d,exist_ok=True);p=d+'\\'+name;os.path.exists(p) or Image.new('RGB',(cw,chh),'white').save(p)
    H=app(['mspaint',p],'MSPaintApp',x,y,w,h);time.sleep(.7);front(H);move(x+w//2,y+20);time.sleep(.3)
    from PIL import ImageGrab
    a=np.asarray(ImageGrab.grab().convert('RGB')).min(2)
    for Y in range(y+60,y+260):
        if (a[Y,x+60:x+460]==255).all() and (a[Y+30,x+60:x+460]==255).all():break
    X=x+60
    while a[Y+20,X-1]==255 and X>x:X-=1
    print('canvas',name,X-x,Y-y)
    for _ in range(thick):sk(0x11,0x6B);time.sleep(.04)
    return H,X,Y
def draw_now(X,Y,S,k=1.,step=9):
    """the same mouse strokes, before filming"""
    for s in S:
        P=[(X+a*k,Y+b*k) for a,b in s];move(*P[0]);time.sleep(.012);_m(2);time.sleep(.008)
        for a,b in zip(P,P[1:]):
            n=max(1,int(math.dist(a,b)/step))
            for i in range(1,n+1):move(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n);time.sleep(.005)
        time.sleep(.012);_m(4);time.sleep(.025)
def stroke(s,t0,t1,pts,sub=10):
    """hold the left button and drag along pts between t0 and t1 (film time); the filmed cursor is this mouse"""
    P=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))];n=max(1,round((t1-t0)*60));q=lambda p:(float(np.interp(p*d[-1],d,P[:,0])),float(np.interp(p*d[-1],d,P[:,1])));st=[0]
    s.at(t0,lambda:(move(*q(0)),time.sleep(.02),_m(2),time.sleep(.02)),.01)
    def f(p):
        k=round(p*n*sub)
        while st[0]<k:st[0]+=1;move(*q(st[0]/(n*sub)));time.sleep(.0022)
    s.tween(t0,t1,f);s.at(t1+.012,lambda:(time.sleep(.03),_m(4)),.03)
    for i in range(n+1):s.cur.append((t0+i/60,*q(i/n)))
    s.st.append((t0,t1))
__all__=[n for n in dir() if n[:2]!='__']
class Street:
    """live Google Street View, signed out, with its own strip of older dates open"""
    def __init__(s,url,x,y,w,h,port=9611):
        s.h=chrome(url,x,y,w,h,port=port,extra=('--hide-crash-restore-bubble',));s.f=cdp(port);e=time.monotonic()+75
        while time.monotonic()<e and not s.f.js("!!document.querySelector('button[jsaction=\"titlecard.timemachineClick\"]')"):time.sleep(1)
        time.sleep(4);s.f.js("document.querySelector('button[jsaction=\"titlecard.timemachineClick\"]').click()");time.sleep(6)
        s.off=s.f.js("[screenX+(outerWidth-innerWidth)/2,screenY+outerHeight-innerHeight-(outerWidth-innerWidth)/2]")
        s.d={k:(s.off[0]+a,s.off[1]+b) for k,a,b in s.f.js("[...document.querySelectorAll('button[aria-label]')].filter(b=>/^[A-Z][a-z]+ 20\\d\\d$/.test(b.getAttribute('aria-label'))).map(b=>{const r=b.getBoundingClientRect();return[b.getAttribute('aria-label'),r.x+r.width/2,r.y+r.height/2]})")or[]};print('street',s.off,s.d)
    def go(s,k,wait=7):
        """a real click on a date; waits off camera until the pictures are there"""
        move(*s.d[k]);_m(2);_m(4);time.sleep(wait)
__all__=[n for n in dir() if n[:2]!='__']
