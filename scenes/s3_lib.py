"""shared by the s3 scenes: real programs that struggle"""
import sys;sys.path.insert(0,'.')
from lib import *
import lib,glob
from lib import _m,_k
nt=C.WinDLL('ntdll');nt.NtSuspendProcess.argtypes=nt.NtResumeProcess.argtypes=[W.HANDLE];os.makedirs('out',exist_ok=True)
PIC=r'C:\Users\sui\Pictures';DL=r'C:\Users\sui\Downloads'
def G(n):
    grab(f'out/{n}.png');print('##',n,[(hex(w[0]),w[1][:30],w[2][:60],w[3]) for w in wins() if w[3][2]>60 and w[3][3]>30 and w[1] not in('Progman','WorkerW','Shell_TrayWnd','mvlayer')])
def TRY(f,*a,**k):
    import traceback
    try:return f(*a,**k)
    except BaseException:traceback.print_exc()
def alpha(h,a):                                                              # the style is set once: that call waits for the program, which may be stopped
    if not u.GetWindowLongPtrW(h,-20)&0x80000:u.SetWindowLongPtrW(h,-20,u.GetWindowLongPtrW(h,-20)|0x80000)
    u.SetLayeredWindowAttributes(h,0,int(max(0,min(1,a))*255),2)
lib.alpha=alpha
# the busy ring turns: lib draws frame 0 of an animated cursor, this one steps it
_di=u.DrawIconEx;_step=[0]
def _draw(dc,x,y,h,w,hh,i,b,f):
    _step[0]+=1;return _di(dc,x,y,h,w,hh,(_step[0]//2)%18,b,f) or _di(dc,x,y,h,w,hh,0,b,f)
u.DrawIconEx=_draw
def pid(h):p=W.DWORD();u.GetWindowThreadProcessId(W.HWND(h),C.byref(p));return p.value
_ph={}
def ph(p):
    if p not in _ph:_ph[p]=k32.OpenProcess(0x1F0FFF,False,p)
    return _ph[p]
def suspend(p):nt.NtSuspendProcess(W.HANDLE(ph(p)))
def resume(p):nt.NtResumeProcess(W.HANDLE(ph(p)))
class Slow:
    """a real program that only runs for duty(t) seconds per video frame; between frames it is stopped"""
    def __init__(s,p,duty=lambda t:.016):s.p,s.duty,s.on=p,duty,False
    def start(s):
        if not s.on:suspend(s.p);s.on=True
    def stop(s):
        if s.on:resume(s.p);s.on=False
    def draw(s,t):
        if s.on and(d:=s.duty(t))>0:resume(s.p);time.sleep(d);suspend(s.p)
u.WindowFromPoint.argtypes=[W.POINT];u.WindowFromPoint.restype=W.HWND;u.GetAncestor.argtypes=[W.HWND,W.UINT];u.GetAncestor.restype=W.HWND
GAPS=[(46.9,47.494),(48.3,49.3),(50.55,51.148),(58.5,59.186),(60.0,61.0),(62.25,62.85)]
def quietgap(t):return any(a<=t<b for a,b in GAPS)
def hangs(hs,wait=12):
    """several programs stop answering at once; returns when Windows has replaced each by its '(Not Responding)' ghost"""
    o=W.POINT();u.GetCursorPos(C.byref(o));P={pid(h) for h in hs};R={}
    for h in hs:r=W.RECT();u.GetWindowRect(h,C.byref(r));R[h]=(r.left,r.top,r.right,r.bottom)
    gh=lambda h:next((z for z in wins() if z[1]=='Ghost' and abs(z[3][0]-R[h][0])<20 and abs(z[3][1]-R[h][1])<20 and abs(z[3][2]-R[h][2]+R[h][0])<30),None)
    for h in hs:[u.PostMessageW(h,0x84,0,0) for _ in range(3000)]
    for p in P:suspend(p)
    def poke(h,t):
        r=R[h]
        for x in range(r[0]+70+37*t%200,r[2]-150,40):
            q=u.WindowFromPoint(W.POINT(x,r[1]+12));q=u.GetAncestor(W.HWND(q),2) if q else 0
            if q==h or(gh(h) and q==gh(h)[0]):click(x,r[1]+12);return
    e=time.monotonic()+wait;k=0
    while time.monotonic()<e and not all(gh(h) for h in hs):
        for h in hs:
            if not gh(h):poke(h,k)
        k+=1;move(o.x,o.y);pump();time.sleep(.6)
    e=time.monotonic()+12
    while time.monotonic()<e and not all('Not Resp' in gh(h)[2] for h in hs if gh(h)):      # touching the ghost brings the white film and the title
        for h in hs[::-1]:
            if gh(h) and 'Not Resp' not in gh(h)[2]:r=R[h];k+=1;click(r[2]-260-37*(k%8),r[1]+12);time.sleep(.15);click(r[2]-60,(r[1]+r[3])//2)
        move(o.x,o.y);time.sleep(.7)
    move(o.x,o.y);time.sleep(1);g_=[gh(h) for h in hs if gh(h)];print('hung',len(g_),'of',len(hs),[z[2] for z in g_]);return g_
def back(hs):
    for p in {pid(h) for h in hs}:resume(p)
    time.sleep(.5)
def cdp_(port,url=None):
    import urllib.request,websocket
    tab=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page' and(not url or url in x['url'])][0];ws=websocket.create_connection(tab['webSocketDebuggerUrl'],timeout=60);n=[0]
    def f(m,wait=True,**p):
        n[0]+=1;ws.send(json.dumps(dict(id=n[0],method=m,params=p)))
        while wait:
            r=json.loads(ws.recv())
            if r.get('id')==n[0]:return r.get('result')
    return f
def js(c,e,wait=True):
    r=c('Runtime.evaluate',wait,expression=e,awaitPromise=True,returnByValue=True);return r and r['result'].get('value')
def chrome_dl(url,x,y,w,h,port,extra=()):
    d=f'C:\\Users\\sui\\chrome{port}\\Default';os.makedirs(d,exist_ok=True)
    json.dump(dict(download=dict(default_directory=DL,prompt_for_download=False),profile=dict(default_content_setting_values=dict(automatic_downloads=1)),browser=dict(show_home_button=False)),open(d+'\\Preferences','w'))
    old={z[0] for z in wins()}                                                # like lib.chrome, without its policy: that prints "managed by your organization"
    print(subprocess.run('reg delete HKLM\\SOFTWARE\\Policies\\Google /f & reg query HKCU\\SOFTWARE\\Policies /s & reg query HKLM\\SOFTWARE\\WOW6432Node\\Policies\\Google /s',shell=True,capture_output=True,text=True).stdout)
    subprocess.Popen([r'C:\Program Files\Google\Chrome\Application\chrome.exe','--no-first-run','--no-default-browser-check','--disable-features=Translate,PrivacySandboxSettings4','--test-type',f'--user-data-dir=C:\\Users\\sui\\chrome{port}',f'--remote-debugging-port={port}','--remote-allow-origins=*',f'--window-position={x},{y}',f'--window-size={w},{h}',*extra,'--new-window',url])
    for _ in range(150):
        time.sleep(.2)
        for z in wins():
            if z[0] not in old and z[1]=='Chrome_WidgetWin_1' and z[3][2]>500:time.sleep(2);place(z[0],x,y,w,h);return z[0]
    raise SystemExit('chrome did not open')
def taskmgr(x,y,w,h):
    H=app(['taskmgr.exe'],'TaskManagerWindow',x,y,w,h);time.sleep(1.5);return H
def opwin(fn,wait=25):
    old={z[0] for z in wins()};fn();e=time.monotonic()+wait
    while time.monotonic()<e:
        time.sleep(.03)
        for z in wins():
            if z[0] not in old and z[1]=='OperationStatusWindow' and z[3][2]>200 and z[3][0]>-9000:return z[0]
    print('no operation window');return 0
def copyhere(src,dst):
    """a real Explorer copy in a process of its own, shown under Explorer's button"""
    return lambda:subprocess.Popen(['powershell','-NoProfile','-Sta','-WindowStyle','Hidden','-c',f"Add-Type -Name S -Namespace W -MemberDefinition '[DllImport(\"shell32.dll\",CharSet=CharSet.Unicode)]public static extern int SetCurrentProcessExplicitAppUserModelID(string s);';[void][W.S]::SetCurrentProcessExplicitAppUserModelID('Microsoft.Windows.Explorer');(New-Object -Com Shell.Application).NameSpace('{dst}').CopyHere('{src}');sleep 900"],creationflags=0x08000000)
def usb(mb=512,letter='E',label='BACKUP'):
    """a small second drive, like an old usb stick"""
    open('dp.txt','w').write(f'create vdisk file="C:\\ProgramData\\stick.vhd" maximum={mb} type=expandable\nselect vdisk file="C:\\ProgramData\\stick.vhd"\nattach vdisk\ncreate partition primary\nformat fs=fat32 label="{label}" quick\nassign letter={letter}\n')
    print(subprocess.run(['diskpart','/s','dp.txt'],capture_output=True,text=True).stdout[-300:])
def dupeguru(dirs,x,y,w,h,hardness=60,ref=()):
    """dirs = folders to compare; ref = the ones whose files are the originals"""
    q=r'C:\Program Files\dupeGuru';E=lambda:[x for x in glob.glob(q+r'\**\dupeguru*.exe',recursive=True)]
    if not E():
        f=r'C:\ProgramData\dg.zip';subprocess.run(['curl.exe','-sL','--retry','5','-o',f,'https://github.com/arsenetar/dupeguru/releases/download/4.3.1/dupeguru-win64_4.3.1.zip']);os.makedirs(q,exist_ok=True);subprocess.run(['tar','-xf',f,'-C',q]);print(os.path.getsize(f),os.listdir(q)[:9])
    p=E()[0];print(p)
    d=os.path.dirname(p)+r'\data';os.makedirs(d,exist_ok=True)
    open(d+r'\last_directories.xml','w').write("<?xml version='1.0' encoding='utf-8'?>\n<directories>"+''.join(f'<root_directory path="{q}"/>' for q in dirs)+''.join(f'<state path="{q}" value="1"/>' for q in ref)+'</directories>')
    open(os.path.dirname(p)+r'\settings.ini','w').write('[General]\n'+'\n'.join(f'{k}={v}' for k,v in dict(FilterHardness=hardness,MatchScaled='true',TableFontSize=14,ReferenceBoldFont='true',Portable='true').items())+'\n')
    H=app([p],'dupeGuru',x,y,w,h);time.sleep(2);front(H);click(x+237,y+93);time.sleep(.8);return H
def audacity(wav,x,y,w,h):
    d=os.environ['APPDATA']+'\\audacity';os.makedirs(d,exist_ok=True)
    open(d+'\\audacity.cfg','w').write('PrefsVersion=1.1.1r1\nWantAssociateFiles=0\n[GUI]\nShowSplashScreen=0\nLabelFontSize=24\nTheme=dark\n[Update]\nUpdateNoticeShown=1\nDefaultUpdatesChecking=0\n[Warnings]\nCopyOrEditUncompressedDataFirstAsk=1\n')
    app([r'C:\Program Files\Audacity\Audacity.exe',wav],'wxWindow')
    for _ in range(14):
        time.sleep(1.2)
        for z in wins():
            if z[1]=='#32770' and re.search('updates|Welcome|Audacity',z[2]):u.SetForegroundWindow(z[0]);time.sleep(.2);key(27);break
    H=[z[0] for z in wins() if z[1]=='wxWindowNR' and z[3][2]>300][0];place(H,x,y,w,h);time.sleep(1);front(H);key(0x11,ord('F'));time.sleep(1);return H
def grey(*hs):
    """hang the windows for the time until back(); for prepared windows made visible"""
    return lambda:hangs(list(hs))
def fetch(c,urls,pause=.05):
    for q in urls:c('Page.navigate',False,url=q+'?download');time.sleep(pause)
def pics(dst,*pats):
    os.makedirs(dst,exist_ok=True)
    for p in pats:
        for f in sorted(glob.glob(p)):
            if not os.path.exists(dst+'\\'+os.path.basename(f)):
                shutil.copy(f,dst);m=1798159000-random.Random(f).randrange(2300)-(43200 if 's3' not in f else 0);os.utime(dst+'\\'+os.path.basename(f),(m,m))
