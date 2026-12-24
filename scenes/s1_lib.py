"""s1 helpers"""
import sys,os;sys.path[:0]=['.','scenes']
from lib import *
from lib import _k,_m
import glob,atexit,threading
def bye():
    print('BYE',flush=True)
    for n in('chrome','Element','vlc','notepad','rundll32','dllhost','robocopy','cmd'):subprocess.Popen(['taskkill','/f','/im',n+'.exe'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL).wait(8) if n!='cmd' else 0
def dog(sec):
    def f():
        import faulthandler;time.sleep(sec);print('WATCHDOG',flush=True);faulthandler.dump_traceback(all_threads=True,file=sys.stdout);sys.stdout.flush()
        try:bye()
        except Exception:pass
        os._exit(3)
    threading.Thread(target=f,daemon=True).start()
atexit.register(bye)                                                           # a program left running would keep the job open for ever
def ps(c):
    r=subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-c',c],capture_output=True,text=True);return(r.stdout+r.stderr).strip()
def sh(n):os.makedirs('out',exist_ok=True);grab(f'out/{n}.png');print(n,[w for w in wins() if w[3][2]>50],flush=True)
def T(f,*a,**k):
    try:return f(*a,**k)
    except BaseException as e:import traceback;traceback.print_exc();print('FAIL',repr(e),flush=True)
# ---------------------------------------------------------------- SYSTEM on the secure desktop
def as_system(cmd):
    """start cmd as SYSTEM in this session with winlogon's token, returns pid"""
    A=C.WinDLL('advapi32',use_last_error=True);K=C.WinDLL('kernel32',use_last_error=True);K.OpenProcess.restype=W.HANDLE;K.GetCurrentProcess.restype=W.HANDLE
    class LA(C.Structure):_fields_=[('n',W.DWORD),('lo',W.DWORD),('hi',W.DWORD),('at',W.DWORD)]
    tk=W.HANDLE();A.OpenProcessToken(W.HANDLE(K.GetCurrentProcess()),0x28,C.byref(tk))
    for p in('SeDebugPrivilege','SeImpersonatePrivilege','SeAssignPrimaryTokenPrivilege'):
        x=LA(1,0,0,2);l=(W.DWORD*2)();A.LookupPrivilegeValueW(None,p,C.byref(l));x.lo,x.hi=l;A.AdjustTokenPrivileges(tk,0,C.byref(x),0,None,None);print(p,C.get_last_error())
    sid=W.DWORD();K.ProcessIdToSessionId(os.getpid(),C.byref(sid));pid=int(ps(f"(Get-Process winlogon|?{{$_.SessionId -eq {sid.value}}}).Id").split()[0]);print('session',sid.value,'winlogon',pid)
    h=K.OpenProcess(0x1000,0,pid);t=W.HANDLE();r=A.OpenProcessToken(W.HANDLE(h),0x2|0x8|0x1,C.byref(t));print('token',r,C.get_last_error())
    d=W.HANDLE();r=A.DuplicateTokenEx(t,0x2000000,None,2,1,C.byref(d));print('dup',r,C.get_last_error())
    class SI(C.Structure):_fields_=[('cb',W.DWORD),('r',C.c_wchar_p),('desk',C.c_wchar_p),('title',C.c_wchar_p)]+[(x,W.DWORD) for x in 'abcdefgh']+[('sw',W.WORD),('c2',W.WORD),('r2',C.c_void_p),('i',W.HANDLE),('o',W.HANDLE),('e',W.HANDLE)]
    class PI(C.Structure):_fields_=[('p',W.HANDLE),('t',W.HANDLE),('pid',W.DWORD),('tid',W.DWORD)]
    si=SI();si.cb=C.sizeof(SI);si.desk='winsta0\\default';pi=PI();b=C.create_unicode_buffer(cmd)
    r=A.CreateProcessWithTokenW(d,0,None,b,0x8000000,None,os.getcwd(),C.byref(si),C.byref(pi));print('create',r,C.get_last_error());return pi.pid
def lockfilm(out,sec,script,img,avatar=None,pw='someone-1224'):
    """lock this PC for real, film it, unlock by typing the password"""
    H=winreg.HKEY_LOCAL_MACHINE;p=r'C:\Users\Public\Pictures\lock.jpg';Image.open(img).convert('RGB').save(p,quality=97)
    reg(r'SOFTWARE\Policies\Microsoft\Windows\Personalization','LockScreenImage',p,1,H);reg(r'SOFTWARE\Policies\Microsoft\Windows\Personalization','LockScreenOverlaysDisabled',1,4,H)
    S=r'SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System';reg(S,'DisableCAD',1,4,H);reg(S,'DisableLockWorkstation',0,4,H);reg(r'SOFTWARE\Microsoft\Windows NT\CurrentVersion\Winlogon','DisableCAD',1,4,H)
    if avatar:
        reg(r'SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\Explorer','UseDefaultTile',1,4,H);d=r'C:\ProgramData\Microsoft\User Account Pictures';os.makedirs(d,exist_ok=True);im=Image.open(avatar).convert('RGB')
        for f,z in(('user.png',448),('user.bmp',448),('user-32.png',32),('user-40.png',40),('user-48.png',48),('user-192.png',192)):im.resize((z,z),3).save(d+'\\'+f)
    n=ps('[Security.Principal.WindowsIdentity]::GetCurrent().Name').split('\\')[-1];print(subprocess.run(['net','user',n,pw,'/fullname:sui'],capture_output=True,text=True))
    ps('gpupdate /target:computer /force')
    os.makedirs('out',exist_ok=True);as_system(f'cmd /c ""{sys.executable}" -u scenes\\s1_sys.py {out} {sec} "{script}" > {out}.err 2>&1"');time.sleep(5);print(open(out+'.err').read(),os.listdir('out'),flush=True)
    print('lock',u.LockWorkStation());time.sleep(sec+4)
    print(open(out+'.log').read() if os.path.exists(out+'.log') else 'no log',flush=True)
# ---------------------------------------------------------------- Element Desktop
import urllib.request,threading
def dl(url,p):
    for _ in range(4):
        r=subprocess.run(['curl.exe','-fsSL','--retry','4','-o',p,url]);
        if r.returncode==0:return p
    raise SystemExit('download '+url)
EX=None
def cdp(port,match='',t=60):
    import websocket;e=time.monotonic()+t
    while time.monotonic()<e:
        try:
            for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json',timeout=2)):
                if x['type']=='page' and match in x['url']:
                    w=websocket.create_connection(x['webSocketDebuggerUrl'],timeout=60,suppress_origin=True)
                    def js(e_,w=w):
                        w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(expression=e_,returnByValue=True,awaitPromise=True))))
                        while 1:
                            r=json.loads(w.recv())
                            if r.get('id')==1:return r['result'].get('result',{}).get('value',r['result'].get('exceptionDetails'))
                    js.w=w;return js
        except OSError:pass
        time.sleep(.3)
    raise SystemExit('no devtools')
def at_css(h,x,y,k):p=W.POINT(0,0);u.ClientToScreen(W.HWND(h),C.byref(p));return p.x+x*k,p.y+y*k
def element_install():
    e=dl('https://packages.element.io/desktop/install/win32/x64/Element%20Setup.exe','element.exe');subprocess.run([e,'--silent'],timeout=240);A=os.environ['LOCALAPPDATA']+r'\element-desktop'
    for _ in range(60):
        x=glob.glob(A+r'\app-*\Element.exe')
        if x:break
        time.sleep(1)
    print('ELEMENT',x);time.sleep(4);subprocess.run('taskkill /f /im Element.exe',shell=True,capture_output=True);time.sleep(1)
    for f in glob.glob(r'C:\Users\*\Desktop\Element.lnk'):os.remove(f)
    global EX;EX=x[-1]
EICON=('Element.lnk',114,911)
def desk(wallp='assets/wall.jpg',extra=()):
    os.path.exists('assets/s1/Element.ico') and shutil.copy('assets/s1/Element.ico','assets/icons/Element.ico');return desktop([EICON,*extra],wallp=wallp)
def element(box,scale=1.5,theme='light',room=None,settings={},lw=250):
    """Element Desktop (after element_install), signed in to the server on localhost. returns (hwnd, js)"""
    import s1_hs,s1_talk;s1_hs.start();x=[EX]
    d=os.environ['APPDATA']+r'\Element';os.makedirs(d,exist_ok=True)
    json.dump({'default_server_config':{'m.homeserver':{'base_url':'http://localhost:8008','server_name':'localhost'}},'update_base_url':None,'disable_guests':True,'setting_defaults':{'layout':'bubble','use_system_theme':False,'theme':theme,'showTwelveHourTimestamps':False,'RoomList.showMessagePreview':True,'UIFeature.feedback':False,'FTUE.userOnboardingButton':False,'Notifications.alwaysShowBadgeCounts':False,'sendTypingNotifications':False,'warnBeforeExit':False,**settings}},open(d+r'\config.json','w'))
    old={z[0] for z in wins()};subprocess.Popen([x[-1],'--remote-debugging-port=9466','--remote-allow-origins=*',f'--force-device-scale-factor={scale}'],creationflags=0x8,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);js=cdp(9466)
    for _ in range(40):
        if js("document.readyState")=='complete':break
        time.sleep(.5)
    time.sleep(3);rid=next(f'!r{i}:localhost' for i,r in enumerate(s1_talk.ROOMS) if r[0]==(room or 'you'))
    print(js("location.href"),js("""(()=>{const s={mx_hs_url:'http://localhost:8008',mx_user_id:'@sui:localhost',mx_access_token:'t',mx_has_access_token:'true',mx_device_id:'SUIPC',mx_is_guest:'false',notifications_hidden:'true',notifications_enabled:'true',notifications_body_enabled:'true',audio_notifications_enabled:'false',mx_last_room_id:'%s',mx_lhs_size:'300'};for(const k in s)localStorage.setItem(k,s[k]);location.hash='#/room/%s';location.reload();return 'ok'})()"""%(rid,rid)))
    time.sleep(8);js=cdp(9466)
    for _ in range(9):                                                       # "verify this device": Later
        r=js("(()=>{const b=[...document.querySelectorAll('.mx_ToastContainer button,.mx_Dialog button')].find(b=>/^(Later|No|Dismiss|Skip|Not now|OK|Close)$/i.test(b.innerText.trim()));if(!b)return 0;b.click();return b.innerText})()")or js("(()=>{const b=[...document.querySelectorAll('button')].find(b=>b.innerText.trim()==='Ok');if(!b)return 0;b.click();return 'Ok'})()");print('toast',r)
        time.sleep(1)
    h=None
    for z in wins():
        if z[0] not in old and z[1]=='Chrome_WidgetWin_1' and z[3][2]>300:h=z[0]
    h=h or win('Element');place(h,*box);time.sleep(2)
    r=js("(()=>{const e=[...document.querySelectorAll('[role=separator],.mx_ResizeHandle')].map(e=>e.getBoundingClientRect()).filter(r=>r.height>200&&r.x>300);return e.length?[e[0].x+e[0].width/2,300]:[...document.querySelectorAll('.mx_RoomView')].map(e=>[e.getBoundingClientRect().x,300])[0]})()");print('list edge',r)
    if r and r[0]>300:
        fr(h);x,y=at_css(h,r[0],r[1],scale);move(x,y);time.sleep(.3);_m(2);time.sleep(.2)
        for i in range(1,21):move(x-i*lw/20,y);time.sleep(.03)
        time.sleep(.3);_m(4);time.sleep(1)
    return h,js
# ---------------------------------------------------------------- show helpers
def google(box,scale=1.75,tabs=()):
    h=chrome('https://www.google.com/',*box,port=9455,extra=[f'--force-device-scale-factor={scale}'],tabs=list(tabs));time.sleep(4);js=cdp(9455,'google.com')
    i=next(x['id'] for x in json.load(urllib.request.urlopen('http://127.0.0.1:9455/json')) if x['type']=='page' and 'google.com' in x['url']);urllib.request.urlopen(f'http://127.0.0.1:9455/json/activate/{i}').read();time.sleep(1)
    fr(h)
    from PIL import ImageGrab
    miss=0
    for n in range(20):                                                      # Google's own "Choose Chrome" card, a wide blue button in the middle: click "Don't use Chrome" above it
        a=np.asarray(ImageGrab.grab(bbox=(700,300,1500,940))).astype(int);m=(abs(a-np.array([48,104,242])).sum(2)<90);R_=m.sum(1);y=[k for k in range(len(R_)) if R_[k]>300]
        print('card',n,len(y),y[:1]);miss=0 if y else miss+1
        if y:x=700+int(np.flatnonzero(m[y[len(y)//2]]).mean());move(x,300+y[0]-40);time.sleep(.3);click(x,300+y[0]-40)
        elif miss>4:break
        time.sleep(1)
    js("scrollTo(0,0);document.querySelector('textarea,input[name=q]').focus()");time.sleep(1);sh('google');return h,js
def fr(h):key(0x87);u.SetForegroundWindow(h);time.sleep(.12)
def opn(s,t,h,box=None,d=.13):s.at(t,lambda:(tab(h,True),box and place(h,*box),alpha(h,.02),u.SetWindowPos(h,0,0,0,0,0,0x43),fr(h)),.05);s.op.append(h);return s.tween(t,t+d,lambda p:alpha(h,.12+.88*out(p)))
def hidecur(s,f):s.pos=lambda t:None if f(t) else Show.pos(s,t)
def wheel(n):_m(0x800,int(120*n))
def photoviewer(p):
    subprocess.Popen(f'rundll32 "C:\\Program Files\\Windows Photo Viewer\\PhotoViewer.dll", ImageView_Fullscreen {p}',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);h=win('Photo Viewer',30);time.sleep(1.5);return h
def slip(s,t,h,d=.13):
    """fade a window in on top without taking the keyboard away"""
    s.at(t,lambda:(tab(h,True),alpha(h,.02),u.SetWindowPos(h,0,0,0,0,0,0x53)),.05);s.op.append(h);return s.tween(t,t+d,lambda p:alpha(h,.12+.88*out(p)))
class Film:
    """frames filmed off a real PC: assets/s1/<name>/index.txt = 'file seconds'. s.post(a,b,Film(name,[(video t,film t),...]).at(a,b))"""
    def __init__(s,name,keys):s.d='assets/s1/'+name+'/';s.I=[(float(l.split()[1]),l.split()[0]) for l in open(s.d+'index.txt') if l.strip()] if os.path.exists(s.d+'index.txt') else [];s.k=keys;s.c=(None,None)
    def pic(s,t):
        if not s.I:return np.zeros((1080,1920,3),np.uint8)
        k=s.k;i=max(0,min(len(k)-2,bisect.bisect_right([a[0] for a in k],t)-1));a,b=k[i],k[i+1];q=a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]);f=s.I[max(0,bisect.bisect_right([z[0] for z in s.I],q+1e-6)-1)][1]
        if f!=s.c[0]:s.c=(f,np.asarray(Image.open(s.d+f).convert('RGB')))
        return s.c[1]
    def at(s,a,b,dim=lambda t:1):
        def f(v,p):
            t=a+(b-a)*p;m=max(0,min(1,dim(t)));v[:]=s.pic(t) if m==1 else (s.pic(t)*m).astype(np.uint8)
        return f
class After:
    def __init__(s,t,w,t1=1e9):s.t,s.t1,s.w,s.on=t,t1,w,True
    def draw(s,t):
        v=s.t<=t<s.t1
        if v!=s.on:u.ShowWindow(W.HWND(s.w.l.h),4 if v else 0);s.on=v
        if v:s.w.draw(t)
TABS=['https://www.youtube.com/','https://www.openstreetmap.org/#map=14/51.5450/-0.0550','https://news.ycombinator.com/','https://www.timeanddate.com/weather/']
LOCK_END=7.3;LOCKMAP=[(0,0),(6.573,8.05),(6.64,8.12),(99,99)]
DOWNMAP=lambda a:[(a,0),(a+99,99)]
# ---------------------------------------------------------------- the rest of the evening
import urllib.parse,base64
class Vlc:
    """VLC playing the song, moved to the song's second"""
    def __init__(s,x,y,w,h,k=1.25):
        s.last=None;d=r'C:\Users\sui\Music';os.makedirs(d,exist_ok=True);m=d+r'\suigetsu - someone like you.mp3';shutil.copy('assets/s2/song.mp3',m)
        subprocess.Popen([r'C:\Program Files\VideoLAN\VLC\vlc.exe','--extraintf','http','--http-password','x','--http-port','8099','--no-qt-privacy-ask','--no-qt-updates-notif','-A','dummy','--no-qt-video-autoresize','--qt-continue','0',m],env=dict(os.environ,QT_SCALE_FACTOR=str(k)))
        s.h=win('VLC media player',40);time.sleep(4);s.go('volume',val=164);s.go('rate',val=.04);place(s.h,x,y,w,h);time.sleep(1)
    def go(s,c,**k):
        r=urllib.request.Request('http://127.0.0.1:8099/requests/status.xml?'+urllib.parse.urlencode(dict(command=c,**k)),headers={'Authorization':'Basic '+base64.b64encode(b':x').decode()})
        try:urllib.request.urlopen(r,timeout=5).read()
        except Exception as e:print('vlc',repr(e))
    def draw(s,t):
        if int(t)!=s.last:s.last=int(t);s.go('seek',val=s.last)
def backup(x,y,w,h,font=18):
    """sui's backup.bat really copying the old phone's pictures, slowly"""
    a=r'C:\Users\sui\Documents\old phone\DCIM';os.makedirs(a+'\\Camera',exist_ok=True);r=random.Random(3);n=0;F=sorted(glob.glob('assets/like/*.jpg')+glob.glob('assets/you/*.jpg'))
    d=datetime.datetime(2023,3,4,14,2,11)
    for i in range(700):
        d+=datetime.timedelta(seconds=r.choice((3,4,9,40,900,90000,260000)));open(f"{a}\\Camera\\{d:%Y%m%d_%H%M%S}.jpg",'wb').write(open(F[i%len(F)],'rb').read()+bytes(r.randrange(200000)))
    b=r'C:\Users\sui\Desktop\backup.bat';open(b,'w',newline='').write('@echo off\r\nrobocopy "C:\\Users\\sui\\Documents\\old phone" "D:\\backup\\old phone" /e /xo /ipg:40 /r:1 /w:1 /njh /ndl /ns /nc\r\npause\r\n')
    return console(f'cmd /c "{b}"','backup.bat',x,y,w,h,font=font)
class Scroll:
    """Element's old messages, scrolled by us: every frame the last message is put where path(t) says (screen px above its resting place), whatever Element does to its list, and read back"""
    def __init__(s,js,k,path,a,b):
        s.js,s.k,s.p,s.a,s.b,s.log=js,k,path,a,b,[]
        js("""(()=>{const p=[...document.querySelectorAll('.mx_ScrollPanel')].sort((a,b)=>b.clientHeight-a.clientHeight)[0];p.style.overflowAnchor='none';p.style.scrollBehavior='auto';p.querySelectorAll('*').forEach(e=>e.style.overflowAnchor='none');p.scrollTop=1e9;
        const T=[...p.querySelectorAll('[data-event-id]')],e=T[T.length-1],id=e.getAttribute('data-event-id'),q=()=>p.querySelector('[data-event-id="'+id+'"]').getBoundingClientRect().top;window.__q0=q();
        window.__go=d=>{const w=window.__q0+d;for(let i=0;i<4&&Math.abs(q()-w)>.2;i++)p.scrollTop+=q()-w;return q()-window.__q0};return e.innerText})()""")
        print('anchor',js("window.__q0"));need=max(path(a+i/60) for i in range(round((b-a)*60)));print('need',need,'got',js(f"window.__go({need/k})")*k);time.sleep(1);print('again',js(f"window.__go({need/k})")*k);sh('prep_scroll');js("window.__go(0)");time.sleep(1);js("window.__go(0)")
    def draw(s,t):
        if s.a<=t<s.b:
            d=round(s.p(t));s.js(f"window.__go({d/s.k})");r=s.js(f"new Promise(r=>{{let n=0;const f=()=>{{const v=window.__go({d/s.k});if(++n>2)r(v);else requestAnimationFrame(f)}};requestAnimationFrame(f);setTimeout(()=>r(window.__go({d/s.k})),150)}})");time.sleep(.02);s.log.append((round(t,3),d,round((r if isinstance(r,(int,float)) else -999)*s.k,1)))
        elif s.log and t>=s.b:print('SCROLL worst',max(abs(a[1]-a[2]) for a in s.log),'steps',max(abs(x[2]-y[2]) for x,y in zip(s.log,s.log[1:])));s.log=[]
def notches(L):
    """[(t,px,dur),...] wheel notches: position at t"""
    return lambda t:sum(px*(.5-.5*math.cos(math.pi*min(1,max(0,(t-a)/d)))) for a,px,d in L)
