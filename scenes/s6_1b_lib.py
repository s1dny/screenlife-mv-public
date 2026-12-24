"""v9-v17: the real programs, each prepared before the take"""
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
def browser(tabs,x,y,w,h,port,scale=1.75,marks=None):
    """Chrome with several tabs, the first one showing"""
    d=f'C:\\Users\\sui\\chrome{port}\\Default';os.makedirs(d,exist_ok=True)
    if marks:json.dump(marks,open(d+'\\Bookmarks','w'));json.dump({'bookmark_bar':{'show_on_all_tabs':True}},open(d+'\\Preferences','w'))
    reg(r'SOFTWARE\Policies\Google\Chrome','DefaultNotificationsSetting',2,root=winreg.HKEY_LOCAL_MACHINE);reg(r'SOFTWARE\Policies\Google\Chrome','PromotionalTabsEnabled',0,root=winreg.HKEY_LOCAL_MACHINE)
    o=chrome(tabs[-1],x,y,w,h,port=port,extra=[f'--force-device-scale-factor={scale}',*tabs[:-1]]);time.sleep(4);return o
CHR='chrome_'
def folder(name,ch,i=[10]):i[0]+=1;return dict(date_added='13400000000000000',date_modified='13400000000000000',id=str(i[0]),name=name,type='folder',children=ch)
def mark_(name,url,i=[1000]):i[0]+=1;return dict(date_added=str(13400000000000000+i[0]),id=str(i[0]),name=name,type='url',url=url)
def goo(typed=''):
    """Google in the first tab, a real Halloween countdown in the second"""
    H['goo']=browser(['https://www.google.com/','https://www.timeanddate.com/countdown/halloween','https://www.wikihow.com/Fall-Asleep','https://archive.org/details/software'],70,50,1330,850,9334,2);c=K['goo']=Cdp(9334,'google.com');front(H['goo'])
    print('promo',c.js("""(x=>x&&(x.click(),1))([...document.querySelectorAll('button,a,div,span')].filter(e=>e.textContent.trim()=="Don't use Chrome").pop())"""));time.sleep(1.5);c.js(FOCUS);key(0x11,0x32);time.sleep(2);shot('countdown')
    if not typed:key(0x11,0x31);time.sleep(.6);c.js(FOCUS);time.sleep(.5);shot('goo')
FOCUS='scrollTo(0,120);document.querySelector("textarea,input[name=q]").focus()'
def con(x=560,y=600,w=1260,h=400):
    """v10's console: find_you.py has just failed"""
    os.environ['PATH']=os.path.dirname(sys.executable)+';'+os.environ['PATH'];h=console('cmd /k prompt $P$G & cls','Command Prompt',x,y,w,h,font=32,cwd=DESK);front(h);tkey('python find_you.py\n');time.sleep(2.5);H['cmd']=h;return h
def errs():
    """...and what was typed into it"""
    front(con());tkey("fucked up\ncan't feel myself\n");time.sleep(.6)
class Aud:
    def __init__(s,x,y,w,h):
        exe=glob.glob(r'C:\Program Files*\Audacity\Audacity.exe')[0];d=os.path.expandvars(r'%APPDATA%\audacity');os.makedirs(d,exist_ok=True)
        m=glob.glob(r'C:\Program Files*\Audacity\modules\mod-script-pipe.dll')[0];iso=datetime.datetime.fromtimestamp(int(os.path.getmtime(m))).strftime('%Y-%m-%dT%H:%M:%S')
        open(d+r'\audacity.cfg','w').write('NewPrefsInitialized=1\n'+f'[ModulePath]\nmod-script-pipe={m}\n[ModuleDateTime]\nmod-script-pipe={iso}\n'.replace('\\','\\\\')+'[Version]\nMajor=3\nMinor=7\n[Module]\nmod-script-pipe=1\n[GUI]\nShowSplashScreen=0\nTheme=light\nLabelFontSize=28\nLabelFontFacename=Segoe UI\nShowClipping=1\n[Update]\nUpdateNoticeShown=1\nDefaultUpdatesChecking=0\n[Locale]\nLanguage=en\n')
        s.h=app([exe],'Audacity',x,y,w,h);e=time.monotonic()+60
        while 'ToSrvPipe' not in os.listdir(r'\\.\pipe') and time.monotonic()<e:
            for z in wins():
                if 'App updates' in z[2]:front(z[0]);key(13);time.sleep(1)
                if z[1]=='#32770' and 'udacity' in z[2]:print('close',z);close(z[0])
            time.sleep(1)
        time.sleep(2);[close(z[0]) for z in wins() if z[1]=='#32770' and 'udacity' in z[2]];time.sleep(1);print('aud',[z for z in wins() if 'udacity' in z[2] or 'wx' in z[1]]);s.h=[z[0] for z in wins() if 'wxWindow' in z[1] and z[3][2]>500][0]
        for _ in range(40):
            try:s.o=open(r'\\.\pipe\ToSrvPipe','w');break
            except OSError as q:print('pipe',q);time.sleep(.5)
        print('pipe open',flush=True);s.i=open(r'\\.\pipe\FromSrvPipe','r');print('both open',flush=True);place(s.h,x,y,w,h)
    def stuck(s,c,n):
        """Audacity does not answer: usually one of its own notices is open"""
        print('AUD stuck',c,[z for z in wins() if 'udacity' in z[2] or 'wx' in z[1] or z[1]=='#32770'],flush=True);grab(f'out/p_stuck{n}.png')
        for z in wins():
            if z[1]=='#32770' and z[0]!=s.h:close(z[0])
        if n>3:os._exit(1)
        s.tm=threading.Timer(8,s.stuck,(c,n+1));s.tm.daemon=True;s.tm.start()
    def __call__(s,c,show=0):
        s.tm=threading.Timer(8,s.stuck,(c,0));s.tm.daemon=True;s.tm.start()
        try:return s.ask(c,show)
        finally:s.tm.cancel()
    def ask(s,c,show):
        s.o.write(c+'\r\n\0');s.o.flush();r=''
        while 1:
            l=s.i.readline()
            if l=='\n' and r:break
            r+=l
        if show or 'Failed' in r:print('AUD',c,'->',r.strip()[-300:])
        return r
WISH='''
local P,ctl=vector.new(0,2,0),minetest.get_worldpath().."/ctl.txt"
local function build()
  local function s(x,y,z,n,p) minetest.swap_node({x=x,y=y,z=z},{name=n,param2=p or 0}) end
  for y=-2,16 do for x=-6,6 do for z=-6,6 do
    local r=math.max(math.abs(x),math.abs(z)) local n="air"
    if y<=13 then n=y==13 and "default:dirt_with_grass" or y>9 and "default:dirt" or "default:stone" end
    if r==2 and y<=14 then n=(x*7+y*13+z*5)%4==0 and "default:mossycobble" or "default:cobble" end
    if r<=1 then n=y<1 and "default:cobble" or y==1 and "default:water_source" or "air" end
    s(x,y,z,n) end end end
  for y=15,16 do s(-2,y,0,"default:fence_wood");s(2,y,0,"default:fence_wood") end
  for x=-2,2 do s(x,17,0,"default:wood") end
  minetest.set_node({x=1,y=5,z=0},{name="default:torch_wall",param2=2});minetest.set_node({x=-1,y=10,z=1},{name="default:torch_wall",param2=3})
end
minetest.register_on_joinplayer(function(p)
  minetest.emerge_area({x=-32,y=-16,z=-32},{x=32,y=32,z=32},function(_,_,left) if left==0 then build() end end)
  minetest.set_timeofday(0.06);p:set_physics_override({gravity=0,speed=0,jump=0});p:set_pos(P)
  p:hud_set_flags({minimap=false,basic_debug=false,crosshair=true});p:set_moon({visible=true,scale=3})
  local i=p:get_inventory();i:set_list("main",{ItemStack("default:torch 3"),ItemStack("default:cobble 41"),ItemStack("default:apple 1"),ItemStack("default:dirt 12"),ItemStack("default:sword_wood 1")})
end)
minetest.register_globalstep(function()
  local f=io.open(ctl);if not f then return end
  local y,pitch,yaw=f:read("n","n","n");f:close()
  for _,p in ipairs(minetest.get_connected_players()) do if yaw then p:set_pos({x=0,y=y,z=0});p:set_look_vertical(pitch);p:set_look_horizontal(yaw) end end
end)
'''
class Luanti:
    def __init__(s,x,y,w,h):
        os.makedirs(r'C:\L',exist_ok=True);G=lambda url,f:sh(f'curl.exe -fsSL --retry 5 --retry-all-errors -o C:\\L\\{f} {url}')
        G('https://github.com/luanti-org/luanti/releases/download/5.18.1/luanti-5.18.1-win64.zip','l.zip');G('https://github.com/pal1000/mesa-dist-win/releases/download/26.3.2/mesa3d-26.3.2-release-msvc.7z','m.7z');G('https://github.com/luanti-org/minetest_game/archive/refs/heads/master.zip','g.zip')
        sh(r'cd /d C:\L & 7z x -y l.zip & 7z x -y -omesa m.7z & 7z x -y g.zip');r=[p for p in glob.glob(r'C:\L\luanti*') if os.path.isdir(p)][0]
        for f in glob.glob(r'C:\L\mesa\x64\*.dll'):shutil.copy(f,r+r'\bin')
        shutil.copytree(r'C:\L\minetest_game-master',r+r'\games\minetest_game',dirs_exist_ok=True)
        s.w=r+r'\worlds\well';m=s.w+r'\worldmods\wish';os.makedirs(m,exist_ok=True);open(m+r'\init.lua','w').write(WISH);open(m+r'\mod.conf','w').write('name = wish\ndepends = default\n')
        open(s.w+r'\world.mt','w').write('gameid = minetest\nworld_name = well\nbackend = sqlite3\nauth_backend = sqlite3\nplayer_backend = sqlite3\ncreative_mode = false\nenable_damage = false\n');open(s.w+r'\map_meta.txt','w').write('mg_name = singlenode\nseed = 24\n[end_of_params]\n')
        open(r+r'\minetest.conf','w').write(f'name = sui\nscreen_w = {w}\nscreen_h = {h-31}\nchat_font_size = 38\nfont_size = 24\nviewing_range = 40\nfps_max = 60\nfps_max_unfocused = 60\nconsole_height = 0.35\nconsole_alpha = 170\nenable_sound = false\nmenu_clouds = false\nview_bobbing_amount = 0\nmg_name = singlenode\ndedicated_server_step = 0.04\npause_on_lost_focus = false\nhud_scaling = 1.4\nvideo_driver = opengl\nrecent_chat_messages = 4\nmouse_sensitivity = 0\n')
        s.cam(2,-1.35,0);env=dict(os.environ,GALLIUM_DRIVER='llvmpipe');s.h=app([r+r'\bin\luanti.exe','--go','--world',s.w,'--name','sui','--logfile',r'C:\L\log.txt'],'Luanti',x,y,w,h,env=env,cwd=r+r'\bin');time.sleep(14)
        s.h=[z[0] for z in wins() if 'luanti' in z[2].lower()][0];place(s.h,x,y,w,h)
    def cam(s,y,p,yaw):
        try:open(s.w+r'\ctl.txt','w').write(f'{y:.3f} {p:.4f} {yaw:.4f}\n')
        except OSError:pass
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
def printer(x,y,w,h):
    print(sh(f'powershell -NoProfile -c "Add-PrinterDriver -Name \'Generic / Text Only\';Add-PrinterPort -Name \'USB001\' -PrinterHostAddress 192.0.2.1;Add-Printer -Name \'{PR}\' -DriverName \'Generic / Text Only\' -PortName \'USB001\';(Get-WmiObject Win32_Printer -Filter \\"Name=\'{PR}\'\\").SetDefaultPrinter().ReturnValue;(Get-WmiObject Win32_Printer -Filter \\"Name=\'{PR}\'\\").Pause().ReturnValue;Get-Printer|ft Name,DriverName,PortName"'))
    iconfont(-24);h=app(f'rundll32 printui.dll,PrintUIEntry /o /n "{PR}"',PR,x,y,w,h);time.sleep(1);iconfont();v=u.FindWindowExW(h,None,'SysListView32',None);[u.SendMessageW(v,0x101E,c,w_) for c,w_ in enumerate((390,250,0,90,120,190,0)) if v];print('list',v);return h
def job(doc,kb=40):
    ws=C.WinDLL('winspool.drv');q=W.HANDLE();ws.OpenPrinterW(PR,C.byref(q),None)
    class DI(C.Structure):_fields_=[('n',C.c_wchar_p),('o',C.c_wchar_p),('t',C.c_wchar_p)]
    ws.StartDocPrinterW(q,1,C.byref(DI(doc,None,'RAW')));ws.StartPagePrinter(q);b=b'x'*kb*1024;r=W.DWORD();ws.WritePrinter(q,b,len(b),C.byref(r));ws.EndPagePrinter(q);ws.EndDocPrinter(q);ws.ClosePrinter(q)
def paperout():
    ws=C.WinDLL('winspool.drv');q=W.HANDLE()
    class PD(C.Structure):_fields_=[('d',C.c_wchar_p),('m',C.c_void_p),('a',W.DWORD)]
    ws.OpenPrinterW(PR,C.byref(q),C.byref(PD(None,None,0xF000C)));r=ws.SetPrinterW(q,0,C.c_void_p(0x10),4);ws.ClosePrinter(q);print('paperout',r)
class Still:
    """a layer whose clock stops with the music"""
    def __init__(s,w,t):s.w,s.t,s.l=w,t,w.l
    def draw(s,t):s.w.draw(min(t,s.t))
def pile(*ks):
    """hung windows (their white ghosts) in this order, front last"""
    for k in ks:
        t=C.create_unicode_buffer(256);u.GetWindowTextW(H[k],t,256);r=W.RECT();u.GetWindowRect(H[k],C.byref(r))
        g_=[z[0] for z in wins() if z[1]=='Ghost' and abs(z[3][0]-r.left)<9 and abs(z[3][1]-r.top)<9]
        for h in(g_ or[H[k]]):u.SetWindowPos(h,W.HWND(-1),0,0,0,0,0x13);u.SetWindowPos(h,W.HWND(-2),0,0,0,0,0x13)
class S(Show):
    def there(s,*ks):
        """windows that are already open when the scene starts, back to front"""
        for k in ks:
            if k in H:s.op.append(H[k])
        return s.at(s.t0-.2,lambda:[(tab(H[k],True),u.SetWindowPos(H[k],0,0,0,0,0,0x43),front(H[k]),alpha(H[k],1)) for k in ks if k in H],.2)
    def up(s,t,k,**a):return s.open(t,H[k],**a) if k in H else print('MISSING',k)
    def words(s,ws,first=True,enter=None,k=.8):
        """type each word inside its sung span"""
        for i,x in enumerate(ws):
            n=ws[i+1]['t0'] if i+1<len(ws) else x['t1'];c=('' if first and i==0 else' ')+x['w'];s.type(c,x['t0']-.012,x['t0']+min(.3,(n-x['t0'])*k))
        if enter:s.at(enter,lambda:(key(13),time.sleep(.45)),.15)
        return s
def tops(*a):
    """rects for Sheep: (t0,t1,x,y,w,h) windows, back to front"""
    return lambda t:[x[2:] for x in a[::-1] if x[0]<=t<x[1]]
def audkeys(wav,labels,x,y,w,h):
    """Audacity driven by keys and mouse only, nothing to wait for: opens wav, imports labels [(t0,t1,text)], fits the window. Returns (hwnd, x of second 0, pixels a second)"""
    exe=glob.glob(r'C:\Program Files*\Audacity\Audacity.exe')[0];d=os.path.expandvars(r'%APPDATA%\audacity');os.makedirs(d,exist_ok=True)
    open(d+r'\audacity.cfg','w').write('NewPrefsInitialized=1\n[Version]\nMajor=3\nMinor=7\n[GUI]\nShowSplashScreen=0\nTheme=light\nLabelFontSize=28\nLabelFontFacename=Segoe UI\nShowClipping=1\n[Update]\nUpdateNoticeShown=1\nDefaultUpdatesChecking=0\n[Locale]\nLanguage=en\n')
    f=DOC+'labels.txt';open(f,'w').write(''.join(f'{a:.3f}\t{b:.3f}\t{t}\n' for a,b,t in labels));app([exe,wav],'Audacity');q=time.monotonic()+16
    while time.monotonic()<q:
        for z in wins():
            if 'App updates' in z[2]:front(z[0]);key(13);time.sleep(.6)
            elif z[1]=='#32770' and 'udacity' in z[2]:close(z[0])
        time.sleep(.5)
    W_=[z for z in wins() if z[1].startswith('wxWindow') and z[3][2]>500];print('aud',W_);o=W_[0][0];place(o,x,y,w,h);time.sleep(.8);front(o);shot('aud0')
    key(0x12,ord('F'));time.sleep(.5);key(ord('I'));time.sleep(.5);shot('audmenu');key(ord('L'));time.sleep(1.5);shot('audopen');tkey(f);key(13);time.sleep(1.5)
    front(o);key(0x11,ord('F'));time.sleep(.5);key(0x11,16,ord('F'));time.sleep(.6)
    from PIL import ImageGrab
    A=lambda:np.asarray(ImageGrab.grab()).astype(int)[y+330:y+480,x:x+w]
    key(0x24);time.sleep(.4);a=A();key(0x11,65);time.sleep(.6);b=A();c=np.flatnonzero((abs(a-b).sum(2)>12).mean(0)>.5);key(0x24);time.sleep(.3);shot('aud1')
    X0,X1=(x+c[0],x+c[-1]) if len(c)>300 else(323,1743);print('wave',X0,X1,len(c));return o,X0,(X1-X0)/4.4
