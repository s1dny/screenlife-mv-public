"""s3_3: Audacity that really plays, one video frame at a time"""
import sys;sys.path.insert(0,'.')
from lib import *
import lib,glob,threading,queue
nt=C.WinDLL('ntdll');nt.NtSuspendProcess.argtypes=nt.NtResumeProcess.argtypes=[W.HANDLE];os.makedirs('out',exist_ok=True)
u.WindowFromPoint.argtypes=[W.POINT];u.WindowFromPoint.restype=W.HWND;u.GetAncestor.argtypes=[W.HWND,W.UINT];u.GetAncestor.restype=W.HWND
def G(n):
    grab(f'out/{n}.png');print('##',n,[(hex(w[0]),w[1][:30],w[2][:60],w[3]) for w in wins() if w[3][2]>60 and w[3][3]>30 and w[1] not in('Progman','WorkerW','Shell_TrayWnd','mvlayer','Windows.UI.Core.CoreWindow')],flush=True)
def alpha(h,a):                                                              # the style is set once: that call waits for the program, which may be stopped
    if not u.GetWindowLongPtrW(h,-20)&0x80000:u.SetWindowLongPtrW(h,-20,u.GetWindowLongPtrW(h,-20)|0x80000)
    u.SetLayeredWindowAttributes(h,0,int(max(0,min(1,a))*255),2)
lib.alpha=alpha
_di=u.DrawIconEx;_step=[0]
def _draw(dc,x,y,h,w,hh,i,b,f):                                             # the busy ring turns
    _step[0]+=1;return _di(dc,x,y,h,w,hh,(_step[0]//2)%18,b,f) or _di(dc,x,y,h,w,hh,0,b,f)
u.DrawIconEx=_draw
def pid(h):p=W.DWORD();u.GetWindowThreadProcessId(W.HWND(h),C.byref(p));return p.value
_ph={}
def ph(p):
    if p not in _ph:_ph[p]=k32.OpenProcess(0x1F0FFF,False,p)
    return W.HANDLE(_ph[p])
_off=set()
def stop(p):
    if p not in _off:nt.NtSuspendProcess(ph(p));_off.add(p)
def go(p):
    if p in _off:nt.NtResumeProcess(ph(p));_off.discard(p)
def rect(h):r=W.RECT();u.GetWindowRect(W.HWND(h),C.byref(r));return r.left,r.top,r.right,r.bottom
def ghosts():return [z for z in wins() if z[1]=='Ghost']
def hangs(h):
    """window h really stops answering; returns when Windows has greyed it"""
    p=pid(h);r=rect(h);o=W.POINT();u.GetCursorPos(C.byref(o));n0={z[0] for z in ghosts()}
    for _ in range(3):
        go(p);time.sleep(.2)
        for _ in range(4000):u.PostMessageW(h,0x84,0,0)
        stop(p);e=time.monotonic()+8
        while time.monotonic()<e:
            for x in range(r[0]+(r[2]-r[0])//2,r[2]-160,30):
                if u.GetAncestor(W.HWND(u.WindowFromPoint(W.POINT(x,r[1]+12)) or 0),2)==h:click(x,r[1]+12);break
            move(o.x,o.y);pump();time.sleep(.3)
            if q:=[z for z in ghosts() if z[0] not in n0]:time.sleep(1.5);print('hung',q);return q[0][0]
    print('HANG failed',h);return 0
class Aud:
    def __init__(s,wav,x,y,w,h):
        exe=glob.glob(r'C:\Program Files*\Audacity\Audacity.exe')[0];d=os.path.expandvars(r'%APPDATA%\audacity');os.makedirs(d,exist_ok=True)
        m=glob.glob(r'C:\Program Files*\Audacity\modules\mod-script-pipe.dll')[0];iso=datetime.datetime.fromtimestamp(int(os.path.getmtime(m))).strftime('%Y-%m-%dT%H:%M:%S')
        open(d+r'\audacity.cfg','w').write('NewPrefsInitialized=1\n'+f'[ModulePath]\nmod-script-pipe={m}\n[ModuleDateTime]\nmod-script-pipe={iso}\n'.replace('\\','\\\\')+'[Version]\nMajor=3\nMinor=7\n[Module]\nmod-script-pipe=1\n[GUI]\nShowSplashScreen=0\nTheme=light\nLabelFontSize=20\n[Update]\nUpdateNoticeShown=1\nDefaultUpdatesChecking=0\n[Locale]\nLanguage=en\n[Warnings]\nCopyOrEditUncompressedDataFirstAsk=1\n[Spectrum]\nMaxFreq=8000\n[NewKeys]\nAmplify=Ctrl+Shift+Y\n')
        subprocess.run(['netsh','advfirewall','firewall','add','rule','name=aud','dir=out','action=block','program='+exe],capture_output=True);subprocess.run('netsh advfirewall set allprofiles state on',shell=True,capture_output=True)      # no Audacity 4 offers
        s.h=app([exe,wav],'Audacity');e=time.monotonic()+60
        while 'ToSrvPipe' not in os.listdir(r'\\.\pipe') and time.monotonic()<e:
            for z in wins():
                if z[1]=='#32770' and 'udacity' in z[2]:print('close',z);close(z[0])
            time.sleep(1)
        q=time.monotonic();e=q+40                                              # notices keep coming for some seconds: updates, welcome, Audacity 4
        while time.monotonic()<min(e,q+7):
            for z in wins():
                if z[1]=='#32770' and u.IsWindowEnabled(W.HWND(z[0])) and re.search('update|elcome|udacity|mport',z[2]):print('close',z,flush=True);close(z[0]);q=time.monotonic()
            time.sleep(.4)
        s.h=[z[0] for z in wins() if 'wxWindow' in z[1] and z[3][2]>500][0];s.p=pid(s.h)
        for _ in range(40):
            try:s.o=open(r'\\.\pipe\ToSrvPipe','w');break
            except OSError:time.sleep(.5)
        s.i=None
        for _ in range(24 if os.environ.get('PIPE')!='0' else 0):
            try:s.i=open(r'\\.\pipe\FromSrvPipe','r');break
            except OSError:time.sleep(.5)
        s.x,s.y,s.w=x,y,w;s.V=(0,x+188,(w-221)/6.45);s.base=None;print('pipes',s.i,[z for z in wins() if 'udacity' in z[2] or 'wx' in z[1] or z[1]=='#32770'],flush=True);place(s.h,x,y,w,h);time.sleep(2);G('s3_o');s.x,s.y,s.w=x,y,w;s.on=None;s.log=[];s.scr=u.GetDC(None)
    def hand(s,c):
        """the same command by keyboard and mouse"""
        go(s.p);n=c.split(':')[0];z=dict(re.findall(r'(\w+)=([\d.]+)',c));o=W.POINT();u.GetCursorPos(C.byref(o));front(s.h)
        if n=='FitInWindow':key(0x11,ord('F'));s.V=(0,s.x+188,(s.w-33-188)/6.45)
        elif n=='FitV':key(0x11,0x10,ord('F'))
        elif n=='ZoomSel':
            a,b=s.sel;key(0x11,ord('E'));s.V=(a,s.x+188,(s.w-23-188)/(b-a))
        elif n=='Stop' and s.head() is not None:key(0x20)
        elif n=='SetTrackVisuals':click(s.x+144,s.y+162);time.sleep(.4);key(ord('M'))
        elif n=='SelectTime':
            a,b=float(z['Start']),float(z['End']);s.sel=(a,b);y=s.y+330;x0,x1=s.px(a),s.px(b)
            if b==0:key(0x24)
            else:
                move(x0,y);time.sleep(.05);_m(2)
                for i in range(9 if b>a else 0):move(x0+(x1-x0)*(i+1)/9,y);time.sleep(.03)
                _m(4)
        time.sleep(.15);move(o.x,o.y);return ''
    def __call__(s,c,show=0,wait=6):
        if not s.i:return s.hand(c)
        if not hasattr(s,'q'):
            s.q=queue.Queue()
            def rd(i=s.i):
                while l:=i.readline():s.q.put(l)
            threading.Thread(target=rd,daemon=True).start()
        while not s.q.empty():s.q.get()
        go(s.p);s.o.write(c+'\r\n\0');s.o.flush();r=''
        while 1:
            try:l=s.q.get(timeout=wait)
            except queue.Empty:print('AUD no answer',c,repr(r[-200:]),flush=True);s.i=None;return s.hand(c)
            if l=='\n' and r:break
            r+=l
        if show or 'Failed' in r:print('AUD',c,'->',r.strip()[-300:],flush=True)
        return r
    def strip(s,y0,y1):
        n=y1-y0;d=getattr(s,'d%d'%n,None) or DIB(s.w,n);setattr(s,'d%d'%n,d);g.BitBlt(d.dc,0,0,s.w,n,s.scr,s.x,s.y+y0,0xCC0020);g.GdiFlush();return d.a[...,:3].astype(int)
    RUL=(126,142)
    def cal(s,a,b,fall,y=(250,560)):
        """times a..b selected: where its edges are on screen. Then px(t) for file time t. fall = (t0,t1) shown, if the edges cannot be read"""
        s('SelectTime: Start=0 End=0');time.sleep(.35);z=s.strip(*y).copy();s(f'SelectTime: Start={a} End={b}');time.sleep(.35);q=s.strip(*y).copy()
        m=(abs(q-z).sum(2)>9).mean(0);m[:186]=0;m[-24:]=0;c=np.nonzero(m>.35)[0];X0=s.x+188;K=(s.w-23-188)/(fall[1]-fall[0]);E=(X0+(a-fall[0])*K,X0+(b-fall[0])*K)
        if len(c)>30:x0,x1=s.x+c[0],s.x+c[-1]+1
        if len(c)<=30 or abs(x0-E[0])>90 or abs(x1-E[1])>90:
            print('CAL guess',a,b,E,len(c),m.max(),(x0,x1) if len(c)>30 else '');x0,x1=E;i=s.n=getattr(s,'n',0)+1;Image.fromarray(q[...,::-1].astype(np.uint8)).save(f'out/cal{i}.png')
        s.V=(a,x0,(x1-x0)/(b-a));print('CAL',a,b,x0,x1,E,flush=True)
    def px(s,t):a,x,k=s.V;return x+(t-a)*k
    def head(s):
        if s.base is None:return None
        c=(abs(s.strip(*s.RUL)-s.base).sum(2)>60).sum(0)*1.;c[:150]=0
        return s.x+float((c*np.arange(len(c))).sum()/c.sum()) if c.sum()>8 else None
    def ready(s):s.base=s.strip(*s.RUL).copy()                                # the ruler without the playhead
    def track(s,f):
        """from now on every frame plays until the playhead is at file time f(t)"""
        s.on=f;stop(s.p)
    def off(s):s.on=None;go(s.p)
    def draw(s,t):
        if not s.on:return
        x=s.px(s.on(t));e=time.monotonic()+.7;h=None
        while time.monotonic()<e:
            h=s.head()
            if h is not None and h>=x-2:break
            go(s.p);time.sleep(.003)
        stop(s.p);s.log.append((round(t,3),round(x),h and round(h)))
import faulthandler;faulthandler.dump_traceback_later(540,exit=True)
