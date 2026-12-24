# choco=vlc
"""109.62-117.65: v15 Notepad cannot find it, v16 a bookmark for later, v17 out of paper, then the music stops and so does the PC. Stands alone (helpers copied from s6_lib)"""
import sys;sys.path[:0]=['.','scenes']
from lib import *
from lib import _k,_m
import ctypes as C,socket,threading,urllib.request,urllib.parse,traceback,glob,websocket
os.makedirs('out',exist_ok=True);T0=time.monotonic();H={};K={}
DOC='C:\\Users\\sui\\Documents\\'
WD=lambda i:line(f'v{i}')['words']
def prep(*fs):
    for f in fs:
        a=time.monotonic()
        try:f()
        except BaseException:traceback.print_exc(file=sys.stdout);grab(f'out/FAIL_{f.__name__}.png')
        for k in H:alpha(H[k],0)
        print('##',f.__name__,round(time.monotonic()-a,1),'total',round(time.monotonic()-T0),flush=True)
def shot(n):dwm.DwmFlush();grab(f'out/p_{n}.png')
def sh(c):return subprocess.run(c,shell=True,capture_output=True,text=True)
def skey(*v):
    for x in v:_k(x,u.MapVirtualKeyW(x,0),0);time.sleep(.03)
    for x in reversed(v):_k(x,u.MapVirtualKeyW(x,0),2)
def tkey(s,d=.02):
    for c in s:ch(c);time.sleep(d)
def newwin(old,cls='',t=8):
    e=time.monotonic()+t
    while time.monotonic()<e:
        for z in wins():
            if z[0] not in old and cls.lower() in(z[1]+'|'+z[2]).lower():return z[0]
        time.sleep(.03)
    raise RuntimeError('no new window '+cls+' '+str([z for z in wins() if z[0] not in old]))
class LF(C.Structure):_fields_=[('h',W.LONG),('w',W.LONG),('e',W.LONG),('o',W.LONG),('wt',W.LONG),('b',C.c_byte*8),('f',C.c_wchar*32)]
def msgfont(px=-28):
    """text size of message boxes, as Settings > Ease of access would"""
    class NCM(C.Structure):_fields_=[('cb',W.UINT)]+[(a,C.c_int) for a in('bw','sw','sh','cw','ch')]+[('cap',LF),('smw',C.c_int),('smh',C.c_int),('sm',LF),('mw',C.c_int),('mh',C.c_int),('menu',LF),('st',LF),('msg',LF),('pad',C.c_int)]
    n=NCM();n.cb=C.sizeof(n);u.SystemParametersInfoW(0x29,n.cb,C.byref(n),0);n.msg.h=px;n.msg.f='Segoe UI';u.SystemParametersInfoW(0x2A,n.cb,C.byref(n),0)
def iconfont(px=-12):
    l=LF();u.SystemParametersInfoW(0x1F,C.sizeof(l),C.byref(l),0);l.h=px;u.SystemParametersInfoW(0x22,C.sizeof(l),C.byref(l),0)
def bigdialogs(size=15):
    """the common Find dialog at a larger font size"""
    p=r'C:\Windows\System32\en-US\comdlg32.dll.mui';b=bytearray(open(p,'rb').read());k='MS Shell Dlg'.encode('utf-16le');i=b.find(k);n=0
    while i>0:
        if b[i-6:i-4]==b'\x08\x00':b[i-6:i-4]=bytes((size,0));n+=1
        i=b.find(k,i+2)
    print(sh(f'takeown /f {p} & icacls {p} /grant *S-1-5-32-544:F').returncode,'dialogs',n);os.rename(p,p+'.old%d'%time.monotonic());open(p,'wb').write(b)
class Cdp:
    def __init__(s,port,match=''):
        t=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page' and match in x['url']][0];s.w=websocket.create_connection(t['webSocketDebuggerUrl']);s.n=0
    def __call__(s,m,**p):
        s.n+=1;s.w.send(json.dumps(dict(id=s.n,method=m,params=p)))
        while 1:
            r=json.loads(s.w.recv())
            if r.get('id')==s.n:return r.get('result',r)
    def js(s,e):r=s('Runtime.evaluate',expression=e,returnByValue=True,awaitPromise=True);return r.get('result',{}).get('value',r)
def browser(tabs,x,y,w,h,port,scale=1.75):
    """Chrome with several tabs, the first one showing"""
    o=chrome(tabs[0],x,y,w,h,port=port,extra=[f'--force-device-scale-factor={scale}'],tabs=tabs[1:]);time.sleep(4);return o
def folder(name,ch,i=[500]):i[0]+=1;return dict(date_added='13400000000000000',date_modified='13400000000000000',id=str(i[0]),name=name,type='folder',children=ch)
def mark_(name,url,i=[1000]):i[0]+=1;return dict(date_added=str(13400000000000000+i[0]),id=str(i[0]),name=name,type='url',url=url)
def con():
    """v10's console: find_you.py has just failed"""
    os.environ['PATH']=os.path.dirname(sys.executable)+';'+os.environ['PATH'];h=console('cmd /k prompt $P$G & cls','Command Prompt',560,600,1260,400,font=32,cwd=DESK);front(h);tkey('python find_you.py\n');time.sleep(2.5);H['cmd']=h;return h
def con_():
    con();tkey("fucked up\ncan't feel myself\n");time.sleep(.6)
class Vlc:
    def __init__(s,f,x,y,w,h):
        s.h=app([r'C:\Program Files\VideoLAN\VLC\vlc.exe','--no-qt-privacy-ask','--no-video-title-show','--start-paused','--no-qt-updates-notif','--no-qt-video-autoresize','--freetype-rel-fontsize=11','--no-osd','--extraintf','oldrc','--rc-host','127.0.0.1:4212','--rc-quiet',f],'VLC media player',x,y,w,h);time.sleep(4);s.c=socket.create_connection(('127.0.0.1',4212));place(s.h,x,y,w,h)
    def __call__(s,c):s.c.sendall((c+'\n').encode())
Z13=106.7
def vlc():
    """IMAG0032.AVI from the garden camera, one source frame per second of file so that a seek is a frame; words in a real .srt next to it"""
    f=lambda x:f'00:{int(x)//60:02d}:{int(x)%60:02d},{int(x%1*1000):03d}';w=WD(13);d='C:\\Users\\sui\\Downloads\\'
    shutil.copy('assets/s6/cam.mp4',d+'IMAG0032.mp4');open(d+'IMAG0032.srt','w').write(''.join(f"{i+1}\n{f((x['t0']-Z13)*32-.2)} --> {f(((w[i+1]['t0'] if i<4 else 108.45)-Z13)*32-.21)}\n{' '.join(q['w'] for q in w[:i+1])}\n\n" for i,x in enumerate(w)))
    v=Vlc(d+'IMAG0032.mp4',90,60,1240,800);K['vlc']=v;H['vlc']=v.h;v('pause');time.sleep(.6);v('seek 1');time.sleep(.6);v('pause');time.sleep(.3)
MW_JS='''window.pick=(w,n)=>{const T=document.createTreeWalker(document.querySelector('#mw-content-text .mw-parser-output'),4);let k=0,x;const R=new RegExp('\\\\b'+w+'\\\\b','i');while(x=T.nextNode()){if(!x.parentElement.closest('p')||x.parentElement.closest('.reference,.navbox'))continue;const m=R.exec(x.data);if(m&&k++==n){const r=document.createRange();r.setStart(x,m.index);r.setEnd(x,m.index+m[0].length);const s=getSelection();s.removeAllRanges();s.addRange(r);let b=r.getBoundingClientRect();scrollBy({left:0,top:b.top+b.height/2-innerHeight/2,behavior:'instant'});b=r.getBoundingClientRect();return [b.left,b.top,b.width,b.height,x.data.slice(Math.max(0,m.index-40),m.index+50)]}}return null};document.documentElement.style.scrollBehavior='auto';1'''
PICK=[('getting',0),('high',2),('from(?= the )',0),('(?<=from )the',0),('microwave',1)];PT=[]
class Saved:
    """the live article; Wikipedia often answers the runner's shared address with 'too many requests', then the same page saved the same day is given to Chrome under its own address"""
    def __init__(s,port,url,d='assets/s6/wiki/'):
        import base64;s.m=json.load(open(d+'index.json'));t=next(x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page' and 'Microwave_oven' in x['url']);s.w=websocket.create_connection(t['webSocketDebuggerUrl']);s.n=0
        def tx(m,**p):s.n+=1;s.w.send(json.dumps(dict(id=s.n,method=m,params=p)))
        def go():
            while 1:
                try:r=json.loads(s.w.recv())
                except Exception:return
                if r.get('method')!='Fetch.requestPaused':continue
                p=r['params'];q=s.m.get(p['request']['url'].split('#')[0])
                if q:tx('Fetch.fulfillRequest',requestId=p['requestId'],responseCode=200,responseHeaders=[dict(name='content-type',value=q[1]+('; charset=utf-8' if 'svg' not in q[1] and 'image' not in q[1] else''))],body=base64.b64encode(open(d+q[0],'rb').read()).decode())
                else:tx('Fetch.failRequest',requestId=p['requestId'],errorReason='Failed')
        tx('Fetch.enable',patterns=[dict(urlPattern='*wikipedia.org*'),dict(urlPattern='*wikimedia.org*')]);threading.Thread(target=go,daemon=True).start();tx('Page.navigate',url=url)
def mw(x=430,y=110,w=1340,h=860):
    url='https://en.wikipedia.org/wiki/Microwave_oven';H['mw']=browser([url,'https://www.wikihow.com/Cook-Rice-in-a-Microwave'],x,y,w,h,9333,1.5);c=K['mw']=Cdp(9333,'Microwave_oven')
    if c.js("!!document.querySelector('#mw-content-text p')")!=True:print('WIKI saved copy',c.js('document.body.innerText.slice(0,80)'));K['saved']=Saved(9333,url);time.sleep(4)
    front(H['mw']);[(key(0x11,0xBB),time.sleep(.2)) for _ in range(5)];time.sleep(1.5);c.js(MW_JS)
    m=c.js('[screenX,screenY,outerWidth,outerHeight,innerWidth,innerHeight,devicePixelRatio]');print('mw',m)
    for q,n in PICK:
        r=c.js(f"pick('{q}',{n})");print(q,r);d=m[6];PT.append((x+(r[0]+r[2]/2)*d,y+h-(m[5]-r[1]-r[3]/2)*d) if isinstance(r,list) else(1000,600))
    shot('mw')
def note(k,path,x,y,w,h,fx,fy,text=''):
    """Notepad on a file with its Find dialog open"""
    n=app(['notepad.exe',path],'Notepad',x,y,w,h);front(n);old={z[0] for z in wins()};key(0x11,ord('F'));f=newwin(old,'Find');u.SetWindowPos(f,0,fx,fy,0,0,0x15);H['n'+k],H['f'+k]=n,f
    if text:front(f);tkey(text)
def cant(f,x,y):
    """Find Next: the real 'Cannot find' box"""
    front(f);old={z[0] for z in wins()};key(13);b=newwin(old,'#32770');u.SetWindowPos(b,0,x,y,0,0,0x15);return b
PR='HP DeskJet 2720 series'
class Still:
    """a layer whose clock stops with the music"""
    def __init__(s,w,t):s.w,s.t,s.l=w,t,w.l
    def draw(s,t):s.w.draw(min(t,s.t))
def tops(*a):
    """rects for Sheep: (t0,t1,x,y,w,h) windows, back to front"""
    return lambda t:[x[2:] for x in a[::-1] if x[0]<=t<x[1]]

class S(Show):
    def there(s,*ks):
        """already open when the scene starts, back to front"""
        s.op+=[H[k] for k in ks if k in H];return s.at(s.t0-.2,lambda:[(tab(H[k],True),u.SetWindowPos(H[k],0,0,0,0,0,0x43),front(H[k]),alpha(H[k],1)) for k in ks if k in H],.2)
    def up(s,t,k,**a):return s.open(t,H[k],**a) if k in H else print('MISSING',k)
    def pop(s,t,k,d=.04):
        """a dialog: no taskbar button of its own"""
        if k in H:s.at(t,lambda:(u.SetWindowPos(H[k],0,0,0,0,0,0x43),front(H[k])),.04);s.tween(t,t+d,lambda p:alpha(H[k],.2+.8*out(p)))
    def words(s,ws,first=True,k=.8):
        for i,x in enumerate(ws):
            n=ws[i+1]['t0'] if i+1<len(ws) else x['t1'];s.type(('' if first and i==0 else' ')+x['w'],x['t0']-.012,x['t0']+min(.3,(n-x['t0'])*k))
        return s
S0=116.5;ORD=['cmd','vlc','mw','n1','f1','x1','n2','f2','x2']                # what is on screen, back to front
# ------------------------------------------------ v15
SN=[('notes.txt',1330,56,560,330,1400,170,'sorry'),('todo.txt',250,560,600,350,390,640,'sorry i'),('groceries.txt',1270,430,600,330,1360,540,'ok so'),('asdf.txt',700,40,640,340,790,150,'what i meant')]
def notes():
    open(DOC+'letter (real).txt','w').write("hey\n\nidk how to start this\n\ni saw someone at the station today and for a sec i thought\n");open(DOC+'letter (real) 2.txt','w').write("hey\n\nnvm\n")
    note('1',DOC+'letter (real).txt',110,80,1240,700,330,320);note('2',DOC+'letter (real) 2.txt',600,250,1180,640,820,470)
    for i,(f,x,y,w,h,bx,by,c) in enumerate(SN):
        note(f's{i}',DESK+'\\'+f,x,y,w,h,-3000,300,c);H[f'b{i}']=cant(H[f'fs{i}'],bx,by)
        for k in H:alpha(H[k],0)
def box(k,f,x,y):H[k]=cant(H[f],x,y);time.sleep(.2)
# ------------------------------------------------ v16
PAGE='https://www.wikihow.com/Stop-Procrastinating'
DEEP="window.deep=(f,r=document)=>{for(const e of r.querySelectorAll('*')){if(f(e))return e;if(e.shadowRoot){const x=deep(f,e.shadowRoot);if(x)return x}}return null};1"
ITEM="deep(e=>e.localName=='bookmarks-item')"
BAR=[150,185]
def later():
    import sqlite3,base64
    J=json.load(open('assets/s6_3/bm.json'));a=json.load(open('assets/s6/bm.json'));p=[x for x in a if x[1]==PAGE];a=[x for x in a if x[1]!=PAGE];r=random.Random(8);rest=J['b']+a[8:];r.shuffle(rest);M=lambda q:[mark_(n,l) for n,l in q]
    P='C:\\Users\\sui\\chrome9335\\Default';os.makedirs(P,exist_ok=True);m=json.load(open('assets/chrome/Bookmarks',encoding='utf8'));ch_=m['roots']['bookmark_bar']['children'];i=1+next(i for i,x in enumerate(ch_) if x['name']=='uni')
    ch_[i:i]=[folder('later',M(p+rest)),folder('later 2',M(rest[5:43])),folder('actually read these',M(a[3:9]))];json.dump(m,open(P+'\\Bookmarks','w',encoding='utf8'))          # sui's own bookmarks, plus the three folders nobody ever opens
    shutil.copy('assets/chrome/Favicons',P+'\\Favicons');q=sqlite3.connect(P+'\\Favicons');ids={};n=q.execute('select max(id) from favicons').fetchone()[0]
    for _,l in p+rest+a:
        d=urllib.parse.urlparse(l).netloc;b=J['ic'].get(d)
        if not b:continue
        if d not in ids:
            b=base64.b64decode(b);n+=1;ids[d]=n;w=Image.open(__import__('io').BytesIO(b)).width;q.execute('insert into favicons(id,url,icon_type) values(?,?,1)',(n,f'https://{d}/favicon.ico'));q.execute('insert into favicon_bitmaps(icon_id,last_updated,image_data,width,height) values(?,?,?,?,?)',(n,13400000000000000,b,w,w))
        q.execute('insert into icon_mapping(page_url,icon_id) values(?,?)',(l,ids[d]))
    q.commit();q.close();print('icons',len(ids))
    msgfont(-12);H['web']=chrome(PAGE,60,40,1330,920,port=9335,extra=['--force-device-scale-factor=1.75'],tabs=[a[0][1],'https://www.timeanddate.com/countdown/halloween','https://www.wikihow.com/Fall-Asleep']);time.sleep(4);c=K['web']=Cdp(9335,'Stop-Procrastinating');front(H['web']);msgfont()
    c('Page.navigate',url='chrome://bookmarks/');time.sleep(2);n=c.js("chrome.bookmarks.search({title:'later'}).then(x=>x.find(y=>!y.url).id)");print('id',n);c('Page.navigate',url=f'chrome://bookmarks/?id={n}');time.sleep(2.5);c.js(DEEP);[(key(0x11,0xBB),time.sleep(.3)) for _ in range(3)];time.sleep(1)
    print('item',c.js(f"(x=>{{if(!x)return 0;x.click();return x.shadowRoot.textContent.trim().slice(0,80)}})({ITEM})"));time.sleep(.5);shot('web')
    r=PS(f"Add-Type -AssemblyName UIAutomationClient,UIAutomationTypes;$e=[Windows.Automation.AutomationElement]::FromHandle([IntPtr]{H['web']});$c=New-Object Windows.Automation.PropertyCondition([Windows.Automation.AutomationElement]::NameProperty,'later');foreach($k in 1..4){{$z=$e.FindAll('Descendants',$c);if($z.Count){{break}};sleep 1}};foreach($q in $z){{$b=$q.Current.BoundingRectangle;\"$([int]$b.X) $([int]$b.Y) $([int]$b.Width) $([int]$b.Height)\"}}");print('later at',r.split('\n'))
    q=[list(map(int,l.split())) for l in r.split('\n') if re.fullmatch(r'-?\d+ -?\d+ \d+ \d+',l.strip())];q=[z for z in q if 100<z[1]<300]
    if q:z=min(q,key=lambda z:z[1]);BAR[:]=[z[0]+z[2]//2,z[1]+z[3]//2]
    skey(0x71);time.sleep(1.2);shot('edit');print('dialog',c.js("(x=>x?x.outerHTML.slice(0,200):0)(deep(e=>e.localName=='cr-dialog'&&e.open))"));skey(27);time.sleep(.6);c.js(f"{ITEM}.click()")
# ------------------------------------------------ v17
ws=C.WinDLL('winspool.drv')
class PD(C.Structure):_fields_=[('d',C.c_wchar_p),('m',C.c_void_p),('a',W.DWORD)]
class ST(C.Structure):_fields_=[(n,W.WORD) for n in('y','m','dw','d','h','mi','s','ms')]
class J1(C.Structure):_fields_=[('id',W.DWORD)]+[(n,C.c_wchar_p) for n in('pr','mach','user','doc','dt','st')]+[(n,W.DWORD) for n in('status','prio','pos','total','printed')]+[('sub',ST)]
def popen():q=W.HANDLE();ws.OpenPrinterW(PR,C.byref(q),C.byref(PD(None,None,0xF000C)));return q
def job(doc,kb=40):
    q=popen()
    class DI(C.Structure):_fields_=[('n',C.c_wchar_p),('o',C.c_wchar_p),('t',C.c_wchar_p)]
    j=ws.StartDocPrinterW(q,1,C.byref(DI(doc,None,'RAW')));ws.StartPagePrinter(q);b=b'x'*kb*1024;r=W.DWORD();ws.WritePrinter(q,b,len(b),C.byref(r));ws.EndPagePrinter(q);ws.EndDocPrinter(q)
    n=W.DWORD();ws.GetJobW(q,j,1,None,0,C.byref(n));b=C.create_string_buffer(n.value);ws.GetJobW(q,j,1,b,n.value,C.byref(n));x=C.cast(b,C.POINTER(J1))[0];x.user='sui';x.pos=0;print('job',j,doc,'owner',ws.SetJobW(q,j,1,C.byref(x),0));ws.ClosePrinter(q);return j
def pstat(cmd,v=None):q=popen();r=ws.SetPrinterW(q,0,C.c_void_p(v),cmd);ws.ClosePrinter(q);return r
def paperout(j):
    q=popen();n=W.DWORD();ws.GetJobW(q,j,1,None,0,C.byref(n));b=C.create_string_buffer(n.value);ws.GetJobW(q,j,1,b,n.value,C.byref(n));x=C.cast(b,C.POINTER(J1))[0];x.status=0x40;x.pos=0;r=ws.SetJobW(q,j,1,C.byref(x),0);ws.ClosePrinter(q);print('paperout',pstat(4,0x10),r)
def cols():
    v=[]
    @C.WINFUNCTYPE(W.BOOL,W.HWND,W.LPARAM)
    def f(h,l):c=C.create_unicode_buffer(64);u.GetClassNameW(h,c,64);c.value=='SysListView32' and v.append(h);return True
    u.EnumChildWindows(H['q'],f,0);[u.SendMessageW(h,0x101E,c,x) for h in v for c,x in enumerate((265,265,60,75,105,150,0))];print('list',v)
def prn():
    print(sh(f'powershell -NoProfile -c "Add-PrinterDriver -Name \'Generic / Text Only\';Add-PrinterPort -Name \'USB001\' -PrinterHostAddress 192.0.2.1;Add-Printer -Name \'{PR}\' -DriverName \'Generic / Text Only\' -PortName \'USB001\'"').stderr[-300:]);u.EnumChildWindows.argtypes=[W.HWND,C.c_void_p,W.LPARAM];pstat(1)
    iconfont(-24);H['q']=app(f'rundll32 printui.dll,PrintUIEntry /o /n "{PR}"',PR,30,600,950,400);time.sleep(1);iconfont()
    for c,d,k in(('01:12','resume_FINAL (2).docx',277),('01:13','resume_FINAL (2).docx',277),('01:31','cover letter.docx',214),('02:47','IMG_1041.jpg',695)):
        clock(c,25);time.sleep(.2);j=job(d,k);K.setdefault('j',j);time.sleep(.3)
    clock('03:58',25);time.sleep(.6);cols();front(H['q']);shot('q')
def wp():
    open(DOC+'idk.rtf','w').write(r'{\rtf1\ansi{\fonttbl{\f0 Calibri;}}\viewkind4\uc1\pard\f0\fs120\par}');H['wp']=app([r'C:\Program Files\Windows NT\Accessories\wordpad.exe',DOC+'idk.rtf'],'WordPad',810,190,1010,790);front(H['wp']);shot('wp')
# ------------------------------------------------ the stop
class One(Sheep):
    """after the stop all sheep stand still but one, who walks on"""
    w=None
    def at(s,i,t):
        f=super().at
        if s.w is None:
            q={j:a for j in range(16) if(a:=f(j,S0)) and a[1]>960};s.w=max((j for j in q if 150<q[j][0]<1450),key=lambda j:min(abs(q[j][0]-q[m][0]) for m in q if m!=j),default=-1);a=q.get(s.w);s.d=0
            if a:s.d=max((1,-1),key=lambda d:min([abs(b[0]-a[0]) for m,b in q.items() if (b[0]-a[0])*d>0]+[999]))
        if i==s.w and t>S0:x,y,_,_,o=f(i,S0);return x+s.d*s.k*30*(t-S0),y,(2,3)[int((t-S0)*5)%2],s.d>0,o
        return f(i,min(t,S0))
u.GhostWindowFromHungWindow.restype=W.HWND;u.GhostWindowFromHungWindow.argtypes=[W.HWND];nt=C.WinDLL('ntdll')
ghost=lambda h:u.GhostWindowFromHungWindow(h)
def restack(k0):
    """k0 came to the front while it hung: put everything that was above it back on top"""
    for k in ORD[ORD.index(k0)+1:]:
        if k not in H:continue
        g=ghost(H[k])
        if g:_k(0xE8,0,0);_k(0xE8,0,2);u.SetForegroundWindow(g);time.sleep(.06)               # Windows' own copies only come forward by being activated
        elif not u.IsHungAppWindow(H[k]):[u.SetWindowPos(H[k],W.HWND(z),0,0,0,0,0x13) for z in(-1,-2)]
def poke(h):r=W.RECT();u.GetWindowRect(h,C.byref(r));click((r.left+r.right)//2,r.top+12);pump();time.sleep(.3)
DEAD=[]
def dead(*ks):
    """these windows' programs really stop answering, in the middle of drawing themselves again: Windows says so in the title and what they had not drawn yet stays white"""
    a=time.monotonic();h=H[ks[0]];p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));q=k32.OpenProcess(0x800,0,p.value);vis=lambda k:bool((g:=ghost(H[k])) and u.IsWindowVisible(g))
    if ks[0] in('web','mw'):K[ks[0]].js("document.documentElement.style.display='none';1");time.sleep(.5)
    for k in ks:u.SetWindowLongPtrW(H[k],-20,u.GetWindowLongPtrW(H[k],-20)&~0x80000);u.SetWindowPos(H[k],None,0,0,0,0,0x37)
    time.sleep(.3);o=W.POINT();u.GetCursorPos(C.byref(o));front(h)
    for _ in range(3):
        for _ in range(9000):u.PostMessageW(h,0x84,0,0)
        for k in ks:u.RedrawWindow(W.HWND(H[k]),None,None,0x1|0x4|0x80|0x200|0x400)            # invalidate, erase now, frame too: drawing itself waits behind the messages above
        nt.NtSuspendProcess(W.HANDLE(q));e=time.monotonic()+9
        while time.monotonic()<e and not all(ghost(H[k]) for k in ks):[poke(H[k]) for k in ks if not ghost(H[k])]
        if any(ghost(H[k]) for k in ks):break
        nt.NtResumeProcess(W.HANDLE(q));time.sleep(.5)
    DEAD.extend(k for k in ks if ghost(H[k]));time.sleep(.5);restack(ks[-1])
    for i in range(8):
        e=time.monotonic()+.8
        while time.monotonic()<e:pump();time.sleep(.05)
        bad=[k for k in DEAD if not vis(k)]
        if not bad:break
        print('   lost',i,bad,[ghost(H[k]) for k in bad],[bool(u.IsWindowVisible(H[k])) for k in bad],[bool(u.IsHungAppWindow(H[k])) for k in bad])
        for k in bad:
            g=ghost(H[k])
            if g:u.ShowWindow(g,4);u.SetWindowPos(g,None,0,0,0,0,0x57)
            if i:poke(H[k])
        if i:restack(min(bad,key=ORD.index))
    move(o.x,o.y);print('dead',ks,[(bool(ghost(H[k])),vis(k)) for k in ks],round(time.monotonic()-a,1),flush=True)
_die=u.DrawIconEx;_n=[0]
def _spin(*a):                                                           # let Windows' busy ring turn: step the real animated cursor
    _n[0]+=1;a=list(a);a[6]=_n[0]//3%18;return _die(*a) or _die(*a[:6],0,*a[7:])
u.DrawIconEx=_spin

ic=desktop();clock('03:58',25);msgfont();bigdialogs()
prep(con_,vlc,mw,notes,later,prn,wp);clock('03:58',25);'vlc' in K and K['vlc']('seek 40');time.sleep(.6)
s=S(6577/60,7059/60);s.add(Mark(),Still(Visualizer(),S0),One(rects=tops((0,999,90,60,1240,800),(0,999,430,110,1340,860),(111.12,112.52,600,250,1180,640),(111.8,999,1330,56,560,330),(112.52,999,60,40,1330,920),(114.44,999,810,190,1010,790),(115.68,999,30,600,950,400))),Nag());s.there('cmd','vlc','mw')
# v15
w=WD(15);s.up(109.63,'n1',d=.08);s.pop(109.68,'f1');s.words(w[1:7]);s.at(111.0,lambda:box('x1','f1',560,560),.2)
s.up(111.12,'n2',d=.05);s.pop(111.16,'f2');s.words(w[7:]);s.at(111.67,lambda:box('x2','f2',1050,690),.2)
for i,t in enumerate((111.80,111.98,112.16,112.30)):s.up(t,f'ns{i}',d=.04);s.pop(t+.05,f'b{i}');ORD+=[f'ns{i}',f'b{i}']
ORD+=['web','wp','q']
# v16
s.at(112.45,lambda:clock('04:03',25));s.up(112.52,'web',d=.1);s.at(112.70,lambda:(skey(0x71),time.sleep(.9),skey(0x11,65)),.2);s.words(WD(16));s.at(113.90,lambda:(skey(13),time.sleep(.7)),.2)
BX,BY=BAR
s.click(113.99,BX,BY);s.at(114.0,lambda:time.sleep(1.2),.2);s.at(114.40,lambda:(skey(27),clock('04:11',25)),.1)
# v17
s.up(114.44,'wp',d=.09);s.words(WD(17))
s.at(115.66,lambda:(tab(H['q'],True),u.SetWindowPos(H['q'],W.HWND(-1),0,0,0,0,0x53),u.SetWindowPos(H['q'],W.HWND(-2),0,0,0,0,0x53)));s.tween(115.66,115.78,lambda p:alpha(H['q'],out(p)));s.op.append(H['q'])
s.at(116.03,lambda:(job('idk.rtf',12),pstat(2),time.sleep(.5)),.2);s.at(116.27,lambda:(paperout(K['j']),cols(),time.sleep(.9)),.3)
# the music stops
for t,k in((116.60,('wp',)),(116.76,('q',)),(116.90,('web',)),(117.02,('b0','ns0')),(117.12,('mw',)),(117.21,('b2','ns2')),(117.29,('vlc',))):s.at(t,lambda k=k:dead(*k),.2)
s.cursor([(109.62,1180,560),(109.8,900,420),(110.9,980,520),(111.1,1010,600),(111.6,1200,640),(112.5,1330,690),(112.9,1250,430),(113.75,900,520),(113.96,BX+4,BY+3),(114.03,BX,BY),(114.14,BX+130,BY+240),(114.38,BX+190,BY+620),(114.7,900,640),(115.4,1340,760),(116.2,1290,820),(116.55,1300,812),(116.72,1500,520),(116.86,1330,470),(117.02,1560,380),(117.2,1700,240),(117.4,1777,208),(117.65,1776,206)])
s.click(117.44,1777,208)
if 'mw' in K:K['mw'].js("try{mw.centralNotice.hideBanner()}catch(e){};document.querySelectorAll('#siteNotice,#centralNotice').forEach(e=>e.remove());1");q,n=PICK[-1];print('mw',K['mw'].js(f"pick('{q}',{n})"))
print('show at',round(time.monotonic()-T0));s.run()
