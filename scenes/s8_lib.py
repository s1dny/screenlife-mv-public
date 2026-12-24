"""s8: hundreds of real windows, moved on the beat. Shared by s8_1, s8_2, s8_3: signatures here stay as they are.
Tried on the runner: CascadeWindows/TileWindows, Win+Tab, Ctrl+Alt+Tab, Win+D, Magnifier zoom() and inv(), contrast() all show up in the grab; Aero Peek does not work there.
IrfanView needs about a second to repaint many windows after a resize. Task View shows the runner's 'Test Mode' line: s.post(a,b,corner).
Pictures: assets/like, you, party, misc; assets/s8/you.jpg = 'you'. Each() callbacks run only on recorded frames, so stills show less movement than a take."""
import sys;sys.path.insert(0,'.');sys.path.insert(0,'scenes')
from lib import *
from lib import _k,_m,_Z
import glob,threading
from PIL import ImageOps
SONGB=[b for b in BEATS if 140.5<b<165]
def B(i):
    """beat i of this span (0 = 140.66, 1 = 141.03 ...), fractions allowed"""
    k=int(math.floor(i));return SONGB[k]+(SONGB[k+1]-SONGB[k])*(i-k)
def mv(h,x,y):u.SetWindowPos(h,None,int(x)-7,int(y),0,0,0x15)
def size(h,x,y,w,ht):u.SetWindowPos(h,None,int(x)-7,int(y),int(w)+14,int(ht)+7,0x14)
def show(h):u.SetWindowPos(h,W.HWND(-1),0,0,0,0,0x53);u.SetWindowPos(h,W.HWND(-2),0,0,0,0,0x53)
def hide(h):u.ShowWindow(h,0)
def rect(h):r=W.RECT();u.GetWindowRect(h,C.byref(r));return r.left+7,r.top,r.right-r.left-14,r.bottom-r.top-7
def newer(old,m,n,t=90):
    e=time.time()+t;r=[]
    while time.time()<e:
        r=[z for z in wins() if z[0] not in old and m.lower() in(z[1]+'|'+z[2]).lower()]
        if len(r)>=n:break
        time.sleep(.3)
    print(m,len(r),'of',n,flush=True);return r
class Set:
    """windows on screen and where they were last put"""
    on=set();at={}
def put(h,x,y,top=False):
    k=(int(x),int(y))
    if Set.at.get(h)!=k:Set.at[h]=k;mv(h,x,y)
    if h not in Set.on:Set.on.add(h);show(h)
    elif top:show(h)
def off(*hs):
    for h in hs:
        if h in Set.on:Set.on.discard(h);hide(h)
def alloff():off(*list(Set.on))
class Each:
    """call f(t) on every recorded frame between a and b"""
    def __init__(s,a,b,f):s.a,s.b,s.f=a,b,f
    def draw(s,t):
        if s.a-1e-6<=t<s.b-1e-6:s.f(t)
class Herds:
    """a crowd, and one lone sheep for the stops"""
    def __init__(s,crowd,solo,stops):s.c,s.o,s.stops=crowd,solo,stops;s.was=None
    def draw(s,t):
        k=any(a-1e-6<=t<b-1e-6 for a,b in s.stops)
        if k!=s.was:s.was=k;u.ShowWindow(W.HWND(s.c.l.h),0 if k else 4);u.ShowWindow(W.HWND(s.o.l.h),4 if k else 0)
        (s.o if k else s.c).draw(t)
class LF(C.Structure):_fields_=[('h',W.LONG),('w',W.LONG),('e',W.LONG),('o',W.LONG),('wt',W.LONG),('b',C.c_byte*8),('f',C.c_wchar*32)]
class NCM(C.Structure):_fields_=[('cb',W.UINT)]+[(a,C.c_int) for a in('bw','sw','sh','cw','ch')]+[('cap',LF),('smw',C.c_int),('smh',C.c_int),('sm',LF),('mw',C.c_int),('mh',C.c_int),('menu',LF),('st',LF),('msg',LF),('pad',C.c_int)]
def bigmsg(px=19):
    """message box text size, the old 'make text bigger' setting"""
    n=NCM();n.cb=C.sizeof(n);u.SystemParametersInfoW(0x29,n.cb,C.byref(n),0);n.msg.h=-px;u.SystemParametersInfoW(0x2A,n.cb,C.byref(n),0)
def boxes(L):
    """many message boxes: L=[(text,title,flags)]; handles in order, hidden"""
    o=[]
    for t,ti,f in L:
        old={z[0] for z in wins()};threading.Thread(target=lambda t=t,ti=ti,f=f:u.MessageBoxW(u.CreateWindowExW(0x80,'mvlayer','',0x80000000,0,0,1,1,None,None,None,None),t,ti,f),daemon=True).start();e=time.monotonic()+5;h=None
        while time.monotonic()<e and not h:
            h=next((z[0] for z in wins() if z[0] not in old and z[1]=='#32770'),None);h or time.sleep(.01)
        if h:hide(h);o.append(h)
    print('boxes',len(o),flush=True);return o
def photos(n=None,seed=3):
    """sui's pictures: copies (small, as saved from the web) in Desktop\\someone like you"""
    P=DESK+r'\someone like you';os.makedirs(P,exist_ok=True);st=json.load(open('assets/s8/stock.json'));o=[]
    src=[f.replace(chr(92),'/') for d in('like','you','party','misc') for f in sorted(glob.glob(f'assets/{d}/*.jpg'))];src=[f for f in src if st.get(f)!=os.path.getsize(f)];random.Random(seed).shuffle(src)     # the old stock pictures never
    for f in ['assets/s8/you.jpg']+src[:n-1 if n else None]:
        q=P+'\\'+os.path.basename(f);im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');im.thumbnail((1024,1024));im.save(q,quality=88);o.append(q)
    print('photos',len(o),flush=True);return o
IVP=lambda:[p for p in(r'C:\Program Files\IrfanView\i_view64.exe',r'C:\Program Files (x86)\IrfanView\i_view32.exe') if os.path.exists(p)][0]
def viewers(files,w=300,h=240,hides=7,own=False):
    """one IrfanView window per picture, hidden, w x h (picture fitted to the window)"""
    d=r'C:\Users\sui\iv';os.makedirs(d,exist_ok=True);open(d+r'\i_view64.ini','w').write('[Viewing]\nFitWindowOption=2\nShowFullScreenName=0\n[WinPosition]\nMaximized=0\nWidth=%d\nHeight=%d\n'%(w+14,h+7))
    old={z[0] for z in wins()};iv=IVP()
    for i,f in enumerate(files):subprocess.Popen([iv,f,f'/hide={hides}',f'/ini={d}\\','/pos=(100,100)']);time.sleep(.14)
    r={z[2].split(' - ')[0].lower():z[0] for z in newer(old,'IrfanView',len(files),60)};o=[r[os.path.basename(f).lower()] for f in files if os.path.basename(f).lower() in r]
    for q,f in zip(o,[f for f in files if os.path.basename(f).lower() in r]):
        k=Image.open(f);k=k.width/k.height if own else 0;a=math.sqrt(w*(h-31)*k);size(q,100,100,a if k else w,a/k+31 if k else h)      # own: the shape of its picture
    time.sleep(1);[hide(q) for q in o];return o
def wide(F):
    return[f for f in F if (lambda i:i.width>i.height*1.2)(Image.open(f))]
def notes(L,px=30):
    """notepad windows, one per (name, text)"""
    d=r'C:\Users\sui\Documents\notes';os.makedirs(d,exist_ok=True);reg(r'Software\Microsoft\Notepad','iPointSize',px*10*72//96);old={z[0] for z in wins()}
    for n,t in L:
        f=d+'\\'+n
        if not os.path.exists(f):open(f,'w').write(t)
        subprocess.Popen(['notepad.exe',f]);time.sleep(.05)
    D={}
    for z in newer(old,'- Notepad',len(L),40):D.setdefault(z[2].lstrip('*').replace(' - Notepad',''),[]).append(z[0])
    o=[D[n].pop() for n,_ in L if D.get(n)];[hide(q) for q in o];return o
_M=[]
def mag():
    if not _M:m=C.WinDLL('Magnification');m.MagInitialize();m.MagSetFullscreenTransform.argtypes=[C.c_float,C.c_int,C.c_int];_M.append(m)
    return _M[0]
def inv(on):
    """Magnifier's 'Invert colors'"""
    E=(C.c_float*25)(*((-1,0,0,0,0, 0,-1,0,0,0, 0,0,-1,0,0, 0,0,0,1,0, 1,1,1,0,1) if on else[float(i%6==0) for i in range(25)]));mag().MagSetFullscreenColorEffect(E)
def zoom(k,cx=960,cy=540):
    """Magnifier, full screen, k times around the point cx,cy"""
    w,h=1920/k,1080/k;x=min(max(cx-w/2,0),1920-w);y=min(max(cy-h/2,0),1080-h);mag().MagSetFullscreenTransform(k,int(x),int(y))
for _f in(u.CascadeWindows,u.TileWindows):_f.argtypes=[W.HWND,W.UINT,C.c_void_p,W.UINT,C.c_void_p]
def cascade(hs,rc=None):r=W.RECT(*rc) if rc else None;u.CascadeWindows(None,0,C.byref(r) if r else None,len(hs),(W.HWND*len(hs))(*hs))
def tile(hs,rc=None,how=0):r=W.RECT(*rc) if rc else None;u.TileWindows(None,how,C.byref(r) if r else None,len(hs),(W.HWND*len(hs))(*hs))
def adopt(hs):
    """remember where Windows itself put them"""
    for h in hs:Set.at[h]=rect(h)[:2]
def strays(known):
    for z in wins():
        if z[0] not in known and z[1] not in('Shell_TrayWnd','Progman','WorkerW','mvlayer','ApplicationFrameWindow','Windows.UI.Core.CoreWindow') and z[3][2]>20:print('STRAY',z[:3]);hide(z[0])
class CDP:
    """drive a chrome() started with port=N"""
    def __init__(s,port,match=''):
        import urllib.request,websocket;T=[q for q in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if q['type']=='page' and match in q['url']];s.w=websocket.create_connection(T[0]['webSocketDebuggerUrl'],timeout=20);s.n=0
    def __call__(s,js):
        s.n+=1;s.w.send(json.dumps(dict(id=s.n,method='Runtime.evaluate',params=dict(expression=js,awaitPromise=True,returnByValue=True))))
        while 1:
            r=json.loads(s.w.recv())
            if r.get('id')==s.n:return r.get('result',{}).get('result',{}).get('value')
FIND='''import os, sys, time, random
from PIL import Image

pics = r"C:\\Users\\sui\\Desktop\\someone like you"

def dhash(path):
    im = Image.open(path).convert("L").resize((17, 16))
    p = list(im.getdata())
    return [p[r*17+c] > p[r*17+c+1] for r in range(16) for c in range(16)]

you = dhash(os.path.join(pics, sys.argv[1]))
files = [f for f in os.listdir(pics) if f != sys.argv[1]]
while True:
    random.shuffle(files)
    for f in files:
        h = dhash(os.path.join(pics, f))
        same = sum(a == b for a, b in zip(you, h)) / 256
        print(f"{f:<28.28} {same:.3f}  {'maybe' if same > .62 else 'no'}", flush=True)
'''
def noglom(on=True):
    """taskbar: 'combine buttons: never', so it overflows"""
    reg(r'Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced','TaskbarGlomLevel',2 if on else 0);r=C.c_size_t();b=C.create_unicode_buffer('TraySettings');u.SendMessageTimeoutW(W.HWND(0xffff),0x1A,0,C.cast(b,C.c_void_p).value,2,3000,C.byref(r))
def consoles(files,which=None):
    """real commands that never stop; {name: hwnd}, hidden"""
    d=r'C:\Users\sui\Documents';open(d+r'\find_you.py','w').write(FIND);py=sys.executable;you=os.path.basename(files[0]);pic=DESK+r'\someone like you'
    open(d+r'\get.py','w').write('import urllib.request as r,os,random,time\nL=os.listdir(r"%s")\nwhile 1:\n    try:r.urlopen("http://127.0.0.1:8000/"+r.pathname2url(random.choice(L))).read()\n    except Exception:pass\n    time.sleep(.03)\n'%pic)
    D=dict(find=(f'"{py}" find_you.py {you}','python  find_you.py',d,40,30,960,560,26),http=(f'"{py}" -m http.server 8000','python -m http.server',pic,900,330,980,560,22),tree=(r'cmd /k "for /l %i in (0,0,1) do @tree /f C:\Users\sui"','tree',r'C:\Users\sui',520,90,760,620,20),
     ping=('cmd /k ping you -t -w 150','ping you -t','C:\\Users\\sui',60,560,820,440,26),robo=(f'cmd /k "for /l %i in (0,0,1) do @robocopy \\"{pic}\\" C:\\Users\\sui\\Documents\\backup /e /is /njh"'.replace('\\"','"'),'robocopy',d,1040,40,840,520,18),
     dirs=(r'cmd /k "for /l %i in (0,0,1) do @dir /s C:\Windows\System32\drivers"','dir /s',r'C:\Users\sui',300,300,900,600,20),net=('cmd /k netstat -ano 1','netstat',r'C:\Users\sui',1000,520,860,480,20),hexd=(r'cmd /k "for /l %i in (0,0,1) do @xxd C:\Users\sui\Desktop\you.png"','xxd you.png',r'C:\Users\sui',120,120,1040,520,20))
    h=r'C:\Windows\System32\drivers\etc\hosts'
    if 'sui' not in open(h).read():open(h,'a').write('\n192.168.1.77 you #sui\n')
    os.environ['PATH']+=r';C:\Program Files\Git\usr\bin'
    o={}
    for n in which or D:
        c,t,w,x,y,ww,hh,f=D[n]
        try:q=console(c,t,x,y,ww,hh,font=f,cwd=w);hide(q);alpha(q,1);o[n]=q;Set.at[q]=(x,y)
        except BaseException as e:print('NOCON',n,repr(e)[:300])
    if 'http' in o:subprocess.Popen([py,d+r'\get.py'],creationflags=0x8000000)
    print('consoles',list(o),flush=True);return o
def programs(files):
    """ordinary Windows programs; {name: hwnd}, hidden"""
    o={}
    def add(n,cmd,match,x,y,w=None,h=None):
        try:q=app(cmd,match);size(q,x,y,w,h) if w else mv(q,x,y);time.sleep(.3);hide(q);o[n]=q;Set.at[q]=(x,y)
        except BaseException as e:print('NOAPP',n,repr(e)[:300])
    add('calc','calc.exe','Calculator',1500,120);add('regedit','regedit.exe','Registry Editor',420,220,900,520);add('taskmgr','taskmgr.exe','Task Manager',1200,300,640,660);add('charmap','charmap.exe','Character Map',160,380);add('perf','perfmon.exe /res','Resource Monitor',700,100,900,700)
    add('event','mmc eventvwr.msc','Event Viewer',60,420,1000,560);add('time','rundll32 shell32.dll,Control_RunDLL timedate.cpl','Date and Time',1330,60);add('font',r'fontview.exe C:\Windows\Fonts\comic.ttf','Comic',300,90,880,620);add('mouse','rundll32 shell32.dll,Control_RunDLL main.cpl','Mouse Prop',860,260)
    add('paint2','mspaint.exe "%s"'%files[5],'Paint',1040,260,800,600);add('wmp',r'C:\Program Files\Windows NT\Accessories\wordpad.exe','WordPad',240,140,860,600)
    print('programs',list(o),flush=True);return o
def folders(n):
    """the same folder opened again and again, with different views"""
    o=[]
    for i in range(n):
        try:q=explorer([DESK+r'\someone like you',DESK,r'C:\Users\sui\Pictures',DESK+r'\someone like you'][i%4],100,100,[900,760,820,980][i%4],[600,520,560,640][i%4],view=[1,4,1,1][i%4],icon=[96,16,48,160][i%4]);hide(q);alpha(q,1);o.append(q)
        except BaseException as e:print('NOFOLDER',repr(e)[:200])
    print('folders',len(o),flush=True);return o
NOTE=['you\n','someone like you\n','milk\nnoodles\n','not them\n','too tall\n','wrong coat\n','ask about the hoodie\n','call mom back\n','laughed at the wrong bit\n','first train 5:42?\n','hi\n','hey\n','u up\n','no\n','no\n','maybe??\n','no thats a coat\n','that is a snowman\n','11 june\n','goodnight\n']
def notelist(n):
    N=['note','you','list','asdf','new','aaa','to do','Untitled2','no','temp'];return[(f'{N[i%10]}{"" if i<10 else i//10+1}.txt',NOTE[i%len(NOTE)]) for i in range(n)]
def mess(hs,seed,x0=-140,y0=-20,x1=1500,y1=760,top=.7):
    r=random.Random(seed)
    for h in hs:put(h,r.uniform(x0,x1),r.uniform(y0,y1),r.random()<top)
def shake8(hs,t,k,px=22):
    """jolt windows around their places, k = 0..1"""
    f=int(t*30)
    for i,h in enumerate(hs):
        if h in Set.on:
            x,y=HOME.setdefault(h,Set.at[h]);r=random.Random(i*31+f);a,b=int(x+r.uniform(-px,px)*k),int(y+r.uniform(-px,px)*k)
            if Set.at.get(h)!=(a,b):Set.at[h]=(a,b);mv(h,a,b)
HOME={}
def corner(v,p):
    """Task View shows the runner's 'Test Mode' lines of the wallpaper, right of the pictures: the same dark from just above them"""
    x=1746 if v[1000:1040,1710:1722].mean()>50 else 1726;v[980:1040,x:1858]=v[916:976,x:1858];v[980:1040,1858:1866]=v[980:1040,1850:1858];v[980:1040,1866:1920]=v[916:976,1866:1920]
class HCS(C.Structure):_fields_=[('cb',W.UINT),('fl',W.DWORD),('s',C.c_wchar_p)]
def contrast(on,wallp=None):
    """Windows' High Contrast theme (left Alt + left Shift + Print Screen); leaving it needs the wallpaper again"""
    q=HCS(C.sizeof(HCS),2|(1 if on else 0),'High Contrast Black');u.SystemParametersInfoW(0x43,C.sizeof(q),C.byref(q),3);time.sleep(3.5)
    if wallp:paper(wallp);time.sleep(.8)
def web(L):
    """Chrome windows of one profile: L=[(url,x,y,w,h)] -> hwnds, hidden"""
    k=r'SOFTWARE\Policies\Google\Chrome'
    for n in('TranslateEnabled','PasswordManagerEnabled'):reg(k,n,0,root=winreg.HKEY_LOCAL_MACHINE)
    reg(k,'DefaultNotificationsSetting',2,root=winreg.HKEY_LOCAL_MACHINE);reg(k,'DefaultGeolocationSetting',2,root=winreg.HKEY_LOCAL_MACHINE);o=[]
    for q,x,y,w,h in L:
        try:z=chrome(q,x,y,w,h,port=9333);Set.at[z]=(x,y);o.append(z)
        except SystemExit:print('NOWEB',q);o.append(None)
    time.sleep(12);[z and hide(z) for z in o];return o
FW='https://www.foto-webcam.eu/webcam/'
