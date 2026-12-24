"""s1_3 helpers: the messenger, films of a real PC, the stage of the last scene"""
import sys,os;sys.path[:0]=[".","scenes"]
from lib import *
from lib import _k,_m
import glob
def ps(c):
    r=subprocess.run(['powershell','-NoProfile','-ExecutionPolicy','Bypass','-c',c],capture_output=True,text=True);return(r.stdout+r.stderr).strip()
def sh(n):os.makedirs('out',exist_ok=True);grab(f'out/{n}.png');print(n,[w for w in wins() if w[3][2]>50],flush=True)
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
    subprocess.run(r'del /q C:\Users\sui\Desktop\Element.lnk C:\Users\Public\Desktop\Element.lnk',shell=True,capture_output=True)
    global EX;EX=x[-1]
def element(box,scale=1.5,theme='light',room=None,settings={},lw=250):
    """Element Desktop (after element_install), signed in to the server on localhost. returns (hwnd, js)"""
    import s1_3_hs as hs;hs.start();x=[EX]
    d=os.environ['APPDATA']+r'\Element';os.makedirs(d,exist_ok=True)
    json.dump({'default_server_config':{'m.homeserver':{'base_url':'http://localhost:8008','server_name':'localhost'}},'update_base_url':None,'disable_guests':True,'setting_defaults':{'layout':'bubble','use_system_theme':False,'theme':theme,'showTwelveHourTimestamps':False,'RoomList.showMessagePreview':True,'UIFeature.feedback':False,'FTUE.userOnboardingButton':False,'Notifications.alwaysShowBadgeCounts':False,'sendTypingNotifications':False,'warnBeforeExit':False,**settings}},open(d+r'\config.json','w'))
    old={z[0] for z in wins()};subprocess.Popen([x[-1],'--remote-debugging-port=9466','--remote-allow-origins=*',f'--force-device-scale-factor={scale}'],creationflags=0x8);js=cdp(9466)
    for _ in range(40):
        if js("document.readyState")=='complete':break
        time.sleep(.5)
    K=sorted({m[0] for r in hs.ROOMS for m in r[3]});hs.TS.update(zip(K,js('%s.map(s=>new Date("2026-"+s.replace(" ","T")).getTime())'%json.dumps(K))));hs.build()
    time.sleep(3);rid=next(f'!r{i}:localhost' for i,r in enumerate(hs.ROOMS) if r[0]==(room or 'you'))
    print(js("location.href"),js("""(()=>{const s={mx_local_settings:'{"pseudonymousAnalyticsOptIn":false}',mx_hs_url:'http://localhost:8008',mx_user_id:'@sui:localhost',mx_access_token:'t',mx_has_access_token:'true',mx_device_id:'SUIPC',mx_is_guest:'false',notifications_hidden:'true',mx_last_room_id:'%s',mx_lhs_size:'300'};for(const k in s)localStorage.setItem(k,s[k]);location.hash='#/room/%s';location.reload();return 'ok'})()"""%(rid,rid)))
    time.sleep(8);js=cdp(9466)
    z=0
    for _ in range(40):                                                      # verify, analytics, new-feature cards: Later / No / Ok, as anyone would
        r=js("(()=>{const b=[...document.querySelectorAll('button,[role=button]')].find(b=>/^(Later|No|Dismiss|Skip|Not now|OK|Got it)$/i.test(b.innerText.trim())&&b.getClientRects().length);if(!b)return 0;const t=(b.closest('[role=alert],[role=dialog],[role=tooltip],.mx_Toast_toast')||b.parentElement).innerText;b.click();return t})()")
        if r:print('card',repr(r));z=0
        else:z+=1
        if z>12:break
        time.sleep(1)
    h=None
    for z in wins():
        if z[0] not in old and z[1]=='Chrome_WidgetWin_1' and z[3][2]>300:h=z[0]
    h=h or win('Element');place(h,*box);time.sleep(2)
    r=js("(()=>{const e=[...document.querySelectorAll('[role=separator],.mx_ResizeHandle')].map(e=>e.getBoundingClientRect()).filter(r=>r.height>200&&r.x>100);return e.length?[e[0].x+e[0].width/2,300]:[...document.querySelectorAll('.mx_RoomView')].map(e=>[e.getBoundingClientRect().x,300])[0]})()");print('list edge',r)
    if r:
        fr(h);x,y=at_css(h,r[0],r[1],scale);move(x,y);time.sleep(.3);_m(2);time.sleep(.2)
        for i in range(1,21):move(x-i*lw/20,y);time.sleep(.03)
        time.sleep(.3);_m(4);time.sleep(1)
    return h,js
def fr(h):key(0x87);u.SetForegroundWindow(h);time.sleep(.12)
def opn(s,t,h,box=None,d=.13):s.at(t,lambda:(tab(h,True),box and place(h,*box),alpha(h,.02),u.SetWindowPos(h,0,0,0,0,0,0x43),fr(h)),.05);s.op.append(h);return s.tween(t,t+d,lambda p:alpha(h,.12+.88*out(p)))
def hidecur(s,f):s.pos=lambda t:None if f(t) else Show.pos(s,t)
def wheel(n):_m(0x800,int(120*n))
class Film:
    """frames filmed off a real PC: assets/s1/<name>/index.txt = 'file seconds'. s.post(a,b,Film(name,[(video t,film t),...]).at(a,b))"""
    def __init__(s,name,keys):s.d='assets/s1_3/'+name+'/';s.I=[(float(l.split()[1]),l.split()[0]) for l in open(s.d+'index.txt') if l.strip()] if os.path.exists(s.d+'index.txt') else [];s.k=keys;s.c=(None,None)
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
T0,T1=9821/60,10698/60
FOLD=DESK+r'\someone like you';CB=(110,50,1480,920);NB=(690,250,660,330);DAWN='assets/wall_dawn.jpg'
def stage():
    """the desktop at 6:05 with the folder, the messenger and the credits prepared. returns (messenger, notepad)"""
    os.makedirs(FOLD,exist_ok=True);st=json.load(open('assets/s8/stock.json')) if os.path.exists('assets/s8/stock.json') else {}
    A=[f.replace(chr(92),'/') for f in sorted(glob.glob('assets/like/*')) if f.lower().endswith(('.jpg','.jpeg','.png'))];A=[f for f in A if st.get(f)!=os.path.getsize(f)]
    for i,f in enumerate(A):q=FOLD+'\\'+os.path.basename(f);shutil.copy(f,q);m=datetime.datetime(2026,12,25,0,24).timestamp()+i*131;os.utime(q,(m,m))
    print('pictures',len(A));c=DESK+r'\credits.txt';open(c,'w',newline='').write('someone like you\r\nsuigetsu\r\nNYUKTA 2022\r\nLeu Shyleika')
    element_install();reg(r'SOFTWARE\Policies\Microsoft\Windows NT\Reliability','ShutdownReasonOn',0,root=winreg.HKEY_LOCAL_MACHINE);reg(r'SOFTWARE\Policies\Microsoft\Windows NT\Reliability','ShutdownReasonUI',0,root=winreg.HKEY_LOCAL_MACHINE)
    ic=desktop([('credits.txt',*CI)],wallp=DAWN);clock('06:05',25)
    print(ps(f"$i=Get-Item '{FOLD}';$i.CreationTime='2026-12-25 00:19:32';$i.LastWriteTime='2026-12-25 04:48:10';$i.CreationTime"))
    H,js=element(CB,1.85);fr(H);click(1180,891);time.sleep(.5);sh('prep_e');alpha(H,0)
    reg(r'Software\Microsoft\Notepad','iPointSize',280);N=app(['notepad.exe',c],'credits',*NB);sh('prep_n');alpha(N,0);return H,N
CI=(1190,640)                                                                  # credits.txt on the desktop
