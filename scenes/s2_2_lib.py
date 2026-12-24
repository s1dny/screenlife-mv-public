import sys;sys.path.insert(0,'.')
import lib as E
from lib import *
from lib import _m,_k
import faulthandler;faulthandler.dump_traceback_later(1500,exit=True)
import urllib.request,urllib.parse,websocket,glob,socket,base64
B=lambda n:24.111+n*.36538         # beat n after the drop
PF=DESK+r'\someone like you'
def get(p,x='',m='GET'):return urllib.request.urlopen(urllib.request.Request(f'http://127.0.0.1:{p}/json{x}',method=m),timeout=30).read()
class Tabs:
    """real Chrome tabs through DevTools; a tab is known by the name it was opened with"""
    def __init__(s,port):s.p=port;s.t={};s.w={}
    def ls(s):return [x for x in json.loads(get(s.p)) if x['type']=='page']
    def adopt(s,n):s.t[n]=s.ls()[0];return s
    def cmd(s,n,meth,**p):
        if n not in s.w:s.w[n]=websocket.create_connection(s.t[n]['webSocketDebuggerUrl'],timeout=25)
        w=s.w[n];w.send(json.dumps(dict(id=7,method=meth,params=p)))
        while 1:
            r=json.loads(w.recv())
            if r.get('id')==7:return r.get('result',r)
    def js(s,n,e):return s.cmd(n,'Runtime.evaluate',expression=e,returnByValue=True,awaitPromise=True).get('result',{}).get('value')
    def new(s,n,url,wait=2.5,js='',bg=False):
        """open a tab and wait until it is there; bg = like ctrl+click"""
        cur=None
        if bg:cur=bg
        s.t[n]=json.loads(get(s.p,'/new?'+urllib.parse.quote(url,safe=':/?&=%+-_.~,@!'),'PUT'));e=time.monotonic()+14
        while time.monotonic()<e:
            time.sleep(.25)
            if s.js(n,'document.readyState')=='complete':break
        for i in range(5):
            if 'Error' not in (s.js(n,'document.title') or ''):break
            time.sleep(7);s.cmd(n,'Page.navigate',url=url);time.sleep(2.5)
        if cur:s.cmd(cur,'Page.bringToFront')
        time.sleep(wait);js and (s.js(n,js),time.sleep(.6))
    def go(s,n,url,wait=2.5,js=''):
        s.cmd(n,'Page.navigate',url=url);time.sleep(1);e=time.monotonic()+14
        while time.monotonic()<e and s.js(n,'document.readyState')!='complete':time.sleep(.25)
        time.sleep(wait);js and (s.js(n,js),time.sleep(.6))
    def front(s,n):s.cmd(n,'Page.bringToFront');time.sleep(.25)
    def at(s,n,sel,H):
        """screen point of an element (css selector or js expression starting with '(')"""
        e=sel if sel[0]=='(' else f'document.querySelector({json.dumps(sel)})'
        r=s.js(n,f"(()=>{{const e={e};if(!e)return null;const b=e.getBoundingClientRect();return [b.x,b.y,b.width,b.height,devicePixelRatio,innerWidth,innerHeight]}})()")
        if not r:print('NO ELEMENT',n,sel);return None
        q=W.RECT();c=next(client(H));u.GetWindowRect(c,C.byref(q));k=r[4];y0=q.bottom-r[6]*k
        return q.left+r[0]*k,y0+r[1]*k,r[2]*k,r[3]*k
def client(H):
    """Chrome's page area window(s)"""
    h=u.FindWindowExW(H,None,'Chrome_RenderWidgetHostHWND',None)
    while h:
        yield h
        h=u.FindWindowExW(H,h,'Chrome_RenderWidgetHostHWND',None)
    yield H
def web(url,x,y,w,h,port,k=1.5,n='0',pre=None):
    """Chrome window with its own profile; k = Windows display scale"""
    P=f'C:\\Users\\sui\\chrome{port}\\Default';os.makedirs(P,exist_ok=True)
    if not os.path.exists(P+'\\Preferences'):json.dump(dict(savefile=dict(default_directory=PF),download=dict(default_directory=PF),browser=dict(has_seen_welcome_page=True),**(pre or{})),open(P+'\\Preferences','w'))
    H=chrome(url,x,y,w,h,port=port,extra=[f'--force-device-scale-factor={k}','--disable-features=Translate,PrivacySandboxSettings4,CalculateNativeWinOcclusion','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding']);time.sleep(1.5);T=Tabs(port).adopt(n);return H,T
def gurl(q,**k):return 'https://www.google.com/search?'+urllib.parse.urlencode(dict(q=q,hl='en',**k))
WHEEL=lambda n:(_m(0x800,int(-120*n)),time.sleep(.45))
DISMISS="[...document.querySelectorAll('button,[role=button],a')].filter(e=>/^(No thanks|Not now|Don.t use Chrome|Stay signed out|Accept all|I agree|Accept|Dismiss|Got it)$/i.test((e.innerText||'').trim())).slice(0,2).forEach(e=>e.click());document.querySelectorAll('.frb-close,[class*=frb-close],#siteNotice,.cn-closeButton').forEach(e=>e.click&&e.click())"
class Vlc:
    """VLC playing the song, paused, moved to the song's second each frame"""
    def __init__(s,x,y,w,h,hold=lambda t:t):
        s.hold=hold;s.last=None;d=r'C:\Users\sui\Music';os.makedirs(d,exist_ok=True);m=d+r'\suigetsu - someone like you.mp3';shutil.copy('assets/s2/song.mp3',m)
        e=dict(os.environ,QT_SCALE_FACTOR='1.25');subprocess.Popen([r'C:\Program Files\VideoLAN\VLC\vlc.exe','--extraintf','http','--http-password','x','--http-port','8099','--no-qt-privacy-ask','--no-qt-updates-notif','-A','dummy','--no-qt-video-autoresize','--qt-continue','0',m],env=e)
        s.h=win('VLC media player',40);time.sleep(4);s.go('volume',val=164);s.go('rate',val=.04);place(s.h,x,y,w,h);time.sleep(1)
    def go(s,c,**k):
        r=urllib.request.Request('http://127.0.0.1:8099/requests/status.xml?'+urllib.parse.urlencode(dict(command=c,**k)),headers={'Authorization':'Basic '+base64.b64encode(b':x').decode()})
        try:urllib.request.urlopen(r,timeout=5).read()
        except Exception as e:print('vlc',repr(e))
    def draw(s,t):
        v=int(s.hold(t))
        if v!=s.last:s.go('seek',val=v);s.last=v;time.sleep(.12)
class Hold:
    """a widget whose time stops inside the given gaps"""
    def __init__(s,w,gaps):s.w,s.g=w,gaps
    def draw(s,t):
        for a,b in s.g:
            if a<=t<b:t=a
        s.w.draw(t)
def pics():return sorted(glob.glob('assets/s2/pics/*.jpg'))
def notepad(path,x,y,w,h,pt=22):
    reg(r'Software\Microsoft\Notepad','iPointSize',int(pt*10));H=app(['notepad.exe',path],os.path.basename(path)+' - Notepad',x,y,w,h);alpha(H,0);reg(r'Software\Microsoft\Notepad','iPointSize',280);return H
def ods(x,y,w,h):
    """sui's list in LibreOffice Calc"""
    subprocess.run([sys.executable,'-m','pip','install','-q','openpyxl']);import openpyxl;from openpyxl.styles import Font
    b=openpyxl.Workbook();a=b.active;a.title='Sheet1'
    for r in ROWS:a.append(r)
    for r in a.iter_rows(min_row=1,max_row=40,max_col=5):
        for c in r:c.font=Font(name='Calibri',size=20,bold=c.row==1);c.number_format='@'
    for c,v in zip('ABCDE',(13,25,38,31,24)):a.column_dimensions[c].width=v*1.32
    d=r'C:\Users\sui\Documents';f=d+r'\people who look like you.xlsx';b.save(f);so=r'C:\Program Files\LibreOffice\program\soffice.exe'
    pr=r'C:\Users\sui\lo\user';os.makedirs(pr,exist_ok=True)
    it=lambda p,n,v:f'<item oor:path="{p}"><prop oor:name="{n}" oor:op="fuse"><value>{v}</value></prop></item>'
    open(pr+r'\registrymodifications.xcu','w').write('<?xml version="1.0" encoding="UTF-8"?><oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'+it('/org.openoffice.Office.Common/Misc','ShowTipOfTheDay','false')+it('/org.openoffice.Setup/Product','ooSetupLastVersion','99.9')+it('/org.openoffice.Office.Common/Misc','FirstRun','false')+it('/org.openoffice.Setup/Office','OfficeRestartInProgress','false')+it('/org.openoffice.Office.Common/Misc','CrashReport','false')+it('/org.openoffice.Office.Common/Misc','ShowDonation','false')+'</oor:items>')
    subprocess.run([so,'-env:UserInstallation=file:///C:/Users/sui/lo','--headless','--convert-to','ods','--outdir',d,f],capture_output=True,timeout=180);os.remove(f)
    subprocess.Popen([so,'-env:UserInstallation=file:///C:/Users/sui/lo','--norestore','--nologo','--calc',d+r'\people who look like you.ods']);H=win('.ods',90);time.sleep(6);place(H,x,y,w,h);time.sleep(2);return H
ROWS=[('when','where','who','why','was it'),
('28 jun','self checkout','guy w/ tote bag','same tote bag','no'),
('3 jul','44 bus','back of a head','hair','no'),
('3 jul','44 bus (again)','different head','hair','no'),
('11 jul','library lvl 2','someone asleep','the hoodie','no'),
('19 jul','station, platform 2','walking really fast','walk','no'),
('2 aug','h&m','staff','laugh','no'),
('2 aug','h&m','mannequin','coat','no'),
('16 aug','outside the thai place','couple','one of them','no'),
('30 aug','dentist','receptionist','said my name right','no'),
('14 sep','aldi','person w/ list','handwriting','no (asked)'),
('5 oct','youtube','background of a vlog','0:41','maybe'),
('6 oct','youtube','same video','0:41 slower','no'),
('9 nov','laundromat','red scarf','scarf','no'),
('1 dec','my building','new neighbour','cough','no')]
CODE='''import cv2, glob, os

def load(f):
    return cv2.resize(cv2.imread(f), (64, 64))

you = load(r"C:\\Users\\sui\\Pictures\\you\\IMG_0432.jpg")
best = []

for f in glob.glob("someone like you/*.jpg"):
    s = cv2.matchTemplate(you, load(f), cv2.TM_CCOEFF_NORMED)
    best.append((round(float(s[0][0]), 2), os.path.basename(f)))
    print(*best[-1])

'''
def vscode(path,x,y,w,h):
    """portable VS Code with sui's settings"""
    z=r'C:\code.zip';subprocess.run(['curl.exe','-sL','--retry','5','-o',z,'https://update.code.visualstudio.com/1.90.2/win32-x64-archive/stable']);subprocess.run(['7z','x','-y','-oC:\\code',z],capture_output=True)
    for f in glob.glob(r'C:\code\resources\app\out\**\*.js',recursive=True):      # this account is an administrator only because the PC is rented
        js_=open(f,encoding='utf8').read()
        if '[Administrator]' in js_:open(f,'w',encoding='utf8',newline='').write(js_.replace(' [Administrator]','').replace('[Administrator]',''));print('patched',os.path.basename(f))
    q=r'C:\code\resources\app\product.json';j=json.load(open(q,encoding='utf8'));j.pop('checksums',None);json.dump(j,open(q,'w',encoding='utf8'))
    S=r'C:\code\data\user-data\User';os.makedirs(S,exist_ok=True)
    json.dump({'window.zoomLevel':1,'editor.fontSize':20,'terminal.integrated.fontSize':20,'editor.fontFamily':'Consolas','terminal.integrated.defaultProfile.windows':'Command Prompt','terminal.integrated.shellIntegration.enabled':False,'terminal.integrated.gpuAcceleration':'off','terminal.integrated.cursorBlinking':False,'workbench.startupEditor':'none','telemetry.telemetryLevel':'off','update.mode':'none','security.workspace.trust.enabled':False,'editor.stickyScroll.enabled':False,'editor.minimap.enabled':False,'editor.quickSuggestions':{'other':'off','comments':'off','strings':'off'},'editor.suggestOnTriggerCharacters':False,'editor.autoIndent':'none','editor.autoClosingBrackets':'never','editor.autoClosingQuotes':'never','extensions.ignoreRecommendations':True,'editor.cursorBlinking':'solid','window.commandCenter':False,'workbench.tips.enabled':False,'editor.parameterHints.enabled':False,'files.autoSave':'off'},open(S+'\\settings.json','w'))
    subprocess.Popen([r'C:\code\Code.exe','--disable-gpu','--disable-extension','vscode.git',os.path.dirname(path),'-g',path+':999'],cwd=os.path.dirname(path));H=win('Visual Studio Code',60);time.sleep(9);place(H,x,y,w,h);time.sleep(1);front(H);key(0x11,0xC0);time.sleep(4);return H
def gate():
    """every print of sui's script waits for our beat"""
    d=r'C:\Users\sui\gate';os.makedirs(d,exist_ok=True);open(d+'\\sitecustomize.py','w').write("import sys,builtins,socket\nif 'find_you' in ' '.join(getattr(sys,'orig_argv',[])):\n    k=socket.socket(socket.AF_INET,socket.SOCK_DGRAM);k.bind(('127.0.0.1',5005));p=builtins.print\n    def f(*a,**b):k.recv(9);p(*a,**b,flush=True)\n    builtins.print=f\n");os.environ['PYTHONPATH']=d
_S=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)
def tick():_S.sendto(b'x',('127.0.0.1',5005))

ZOOM=lambda z:dict(partition=dict(default_zoom_level=dict(x=math.log(z,1.2))))       # page zoom, as set in chrome://settings
def viewer(p,x,y,w,h):
    old={z[0] for z in wins()};subprocess.Popen(f'rundll32 "C:\\Program Files\\Windows Photo Viewer\\PhotoViewer.dll", ImageView_Fullscreen {p}');e=time.monotonic()+30
    while time.monotonic()<e:
        time.sleep(.2)
        for z in wins():
            if z[0] not in old and 'Windows Photo Viewer' in z[2]:time.sleep(.8);place(z[0],x,y,w,h);alpha(z[0],0);return z[0]
    raise SystemExit('no viewer')
def pop(h,x,y,w,t):place(h,x,y,w,t);alpha(h,0);return h
def real_hang(h):
    """layered windows never get the white film"""
    u.SetWindowLongPtrW(h,-20,u.GetWindowLongPtrW(h,-20)&~0x80000);u.SetWindowPos(h,None,0,0,0,0,0x37);time.sleep(.3);hang(h)
SEL="(()=>{const p=[...document.querySelectorAll('#mw-content-text p')].find(p=>p.innerText.length>90);const r=document.createRange();r.selectNodeContents(p);const q=getSelection();q.removeAllRanges();q.addRange(r)})()"
WIKI="(()=>{document.querySelectorAll('.frb-close,[class*=frb-close]').forEach(e=>e.click());const h=document.querySelector('h1');scrollTo(0,h.getBoundingClientRect().top+scrollY-20)})()"

TAB=lambda name:"(()=>{const a=[...document.querySelectorAll('a')].find(e=>e.innerText.trim()=='%s'&&e.getBoundingClientRect().width);a&&a.click();return !!a})()"%name       # Google's own Images / Forums links

def web(url,x,y,w,h,port,k=1.5,n='0',pre=None,js=DISMISS,_w=web):
    """as before, with an ad blocker and without Google's survey pop-ups; launched on the page itself, so the address bar is not selected"""
    H,T=_w(url,x,y,w,h,port,k,n,pre);T.cmd(n,'Network.enable');T.cmd(n,'Network.setBlockedURLs',urls=['*scone-pa*','*consumersurveys*','*/feedback/js/*','*ogads-pa*','*googlesyndication*','*doubleclick*','*adservice*','*amazon-adsystem*','*googletagservices*']);T.cmd(n,'Page.reload');time.sleep(5);js and T.js(n,js);return H,T
def ddg(q):return 'https://duckduckgo.com/?'+urllib.parse.urlencode(dict(q=q,iax='images',ia='images'))
def newest(h):
    """Explorer: newest first"""
    print('sort',PS(f"$z=0;$d=$({_sw(h)}).Document;$d.SortColumns='prop:-System.DateModified;';$d.SortColumns"))
def refresh(h):PS(f"$($sh.Windows()|?{{$_.HWND -eq {h}}}|select -First 1).Refresh()")
