"""v12-v14: a well in Luanti, a raccoon in VLC, ramen on wikiHow"""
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
def goo(typed=''):
    """Google in the first tab, a real Halloween countdown in the second"""
    H['goo']=browser(['https://www.google.com/','https://www.timeanddate.com/countdown/halloween','https://www.wikihow.com/Fall-Asleep','https://archive.org/details/software'],70,50,1330,850,9334,2);c=K['goo']=Cdp(9334,'google.com');front(H['goo'])
    print('promo',c.js("""(x=>x&&(x.click(),1))([...document.querySelectorAll('button,a,div,span')].filter(e=>e.textContent.trim()=="Don't use Chrome").pop())"""));time.sleep(1.5);c.js(FOCUS);key(0x11,0x32);time.sleep(2);shot('countdown')
    if not typed:key(0x11,0x31);time.sleep(.6);c.js(FOCUS);time.sleep(.5);shot('goo')
FOCUS='scrollTo(0,120);document.querySelector("textarea,input[name=q]").focus()'
def con():
    """v10's console: find_you.py has just failed"""
    os.environ['PATH']=os.path.dirname(sys.executable)+';'+os.environ['PATH'];h=console('cmd /k prompt $P$G & cls','Command Prompt',560,600,1260,400,font=32,cwd=DESK);front(h);tkey('python find_you.py\n');time.sleep(2.5);H['cmd']=h;return h
def errs():
    """...and what was typed into it"""
    front(con());tkey("fucked up\ncan't feel myself\n");time.sleep(.6)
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
  for y=15,16 do s(-2,y,-1,"default:fence_wood");s(2,y,-1,"default:fence_wood") end
  for x=-2,2 do s(x,17,-1,"default:wood") end
  minetest.set_node({x=1,y=5,z=0},{name="default:torch_wall",param2=2});minetest.set_node({x=-1,y=10,z=1},{name="default:torch_wall",param2=3})
end
minetest.register_on_joinplayer(function(p)
  minetest.emerge_area({x=-32,y=-16,z=-32},{x=32,y=32,z=32},function(_,_,left) if left==0 then build() for _,d in ipairs({.1,2,8}) do minetest.after(d,function() minetest.fix_light({x=-16,y=-16,z=-16},{x=16,y=32,z=16}) end) end end end)
  minetest.set_timeofday(0.985);p:set_hp(3);p:set_physics_override({gravity=0,speed=0,jump=0});p:set_pos(P)
  p:hud_set_flags({minimap=false,basic_debug=false,crosshair=true});p:set_moon({visible=true,scale=1.3})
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
        open(r+r'\minetest.conf','w').write(f'name = sui\nscreen_w = {w}\nscreen_h = {h-31}\nchat_font_size = 38\nfont_size = 24\nviewing_range = 40\nfps_max = 60\nfps_max_unfocused = 60\nconsole_height = 0.35\nconsole_alpha = 170\nenable_sound = false\nmenu_clouds = false\nview_bobbing_amount = 0\nmg_name = singlenode\ndedicated_server_step = 0.04\npause_on_lost_focus = false\nhud_scaling = 1.4\nvideo_driver = opengl\nrecent_chat_messages = 5\nshow_statusline_on_connect = false\ntime_speed = 0\nmouse_sensitivity = 0\n')
        s.cam(2,.4,0);env=dict(os.environ,GALLIUM_DRIVER='llvmpipe');s.h=app([r+r'\bin\luanti.exe','--go','--world',s.w,'--name','sui','--logfile',r'C:\L\log.txt'],'Luanti',x,y,w,h,env=env,cwd=r+r'\bin');time.sleep(14)
        s.h=[z[0] for z in wins() if 'luanti' in z[2].lower()][0];place(s.h,x,y,w,h)
    def cam(s,y,p,yaw):
        try:open(s.w+r'\ctl.txt','w').write(f'{y:.3f} {p:.4f} {yaw:.4f}\n')
        except OSError:pass
class Vlc:
    def __init__(s,f,x,y,w,h):
        s.h=app([r'C:\Program Files\VideoLAN\VLC\vlc.exe','--no-qt-privacy-ask','--no-video-title-show','--no-qt-updates-notif','--no-qt-video-autoresize','--freetype-rel-fontsize=14','--no-osd','--input-repeat=9999','--extraintf','oldrc:http','--http-password','x','--http-port','8099','--rc-host','127.0.0.1:4212','--rc-quiet',f],'VLC media player',x,y,w,h);time.sleep(4);s.c=socket.create_connection(('127.0.0.1',4212));place(s.h,x,y,w,h)
    def __call__(s,c):s.c.sendall((c+'\n').encode())
    def web(s,c,**k):
        import base64;q=urllib.request.Request('http://127.0.0.1:8099/requests/status.xml?'+urllib.parse.urlencode(dict(command=c,**k)),headers={'Authorization':'Basic '+base64.b64encode(b':x').decode()});return urllib.request.urlopen(q,timeout=5).read()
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
            n=ws[i+1]['t0'] if i+1<len(ws) else x['t1'];c=('' if first and i==0 else' ')+x['w'];s.type(c,x['t0']-.012,x['t0']+min(.22,(n-x['t0'])*k))
        if enter:s.at(enter,lambda:(key(13),time.sleep(.45)),.15)
        return s
def tops(*a):
    """rects for Sheep: (t0,t1,x,y,w,h) windows, back to front"""
    return lambda t:[x[2:] for x in a[::-1] if x[0]<=t<x[1]]
Z13=106.70;F0=8                                                            # window opens; first frame of the clip that is shown
def vlc(x=200,y=50,w=1120,h=900):
    """a raccoon filmed with a torch, one source frame per second of file so that a seek is a frame; the words are a real .srt next to it"""
    f=lambda x:f'00:{int(x)//60:02d}:{int(x)%60:02d},{int(x%1*1000):03d}';W_=WD(13);d='C:\\Users\\sui\\Downloads\\';k=lambda t:F0+int((t-Z13)*30+.5)
    shutil.copy('assets/s6_2/raccoon.mp4',d+'MVI_0413.mp4');open(d+'MVI_0413.srt','w').write(''.join(f"{i+1}\n{f(k(q['t0'])-.3)} --> {f((k(W_[i+1]['t0']) if i<4 else 78)-.31)}\n{' '.join(z['w'] for z in W_[:i+1])}\n\n" for i,q in enumerate(W_)))
    v=Vlc(d+'MVI_0413.mp4',x,y,w,h);K['vlc']=v;H['vlc']=v.h;front(v.h);v(f'seek {F0}');time.sleep(1);shot('vlc')
R0=32.77                                                                   # second of the clip at Z13
class Mpv:
    def __init__(s,f,x,y,w,h):
        if not os.path.exists(r'C:\mpv\mpv.exe'):
            sh(r'curl.exe -fsSL --retry 5 --retry-all-errors -o C:\v.7z https://github.com/shinchiro/mpv-winbuild-cmake/releases/download/20261210/mpv-x86_64-20261210-git-afd386480c.7z & 7z x -y C:\v.7z -oC:\mpv')
            for p in glob.glob(r'C:\Program Files\Google\Chrome\Application\*\vulkan-1.dll')[:1]:shutil.copy(p,'C:\\mpv\\')
        s.h=app([r'C:\mpv\mpv.exe','--no-config','--pause','--keep-open=always','--no-audio','--hr-seek=yes','--vo=gpu','--gpu-context=d3d11','--d3d11-warp=yes','--d3d11-flip=no','--osd-level=0','--script-opts=osc-visibility=always,osc-layout=bottombar,osc-scalewindowed=1.3','--sub-auto=exact','--sub-font=Segoe UI','--sub-bold=yes','--sub-font-size=50','--sub-border-size=3','--sub-pos=88','--no-keepaspect-window','--cursor-autohide=no',f'--geometry={w}x{h-30}+{x}+{y}',r'--input-ipc-server=\\.\pipe\mpv62',f],'- mpv',x,y,w,h);time.sleep(2);place(s.h,x,y,w,h);s.f=open(r'\\.\pipe\mpv62','r+b',buffering=0);s.b=b'';s.n=0
    def __call__(s,*c,until=None):
        s.n+=1;s.f.write((json.dumps(dict(command=c,request_id=s.n))+'\n').encode());o=None
        while 1:
            while b'\n' not in s.b:s.b+=s.f.read(4096)
            l,s.b=s.b.split(b'\n',1);j=json.loads(l)
            if j.get('request_id')==s.n:
                o=j
                if not until or j.get('error')!='success':return o
            if until and j.get('event')==until and o:return o
    def go(s,t):s('seek',round(t,3),'absolute+exact',until='playback-restart');time.sleep(.05)
def mpv(x=200,y=50,w=1120,h=900):
    f=lambda x:f'00:{int(x)//60:02d}:{int(x)%60:02d},{int(x%1*1000):03d}';W_=WD(13);d='C:\\Users\\sui\\Downloads\\';k=lambda t:R0+t-Z13-.02
    shutil.copy('assets/s6_2/raccoon_full.mp4',d+'MVI_0413.mp4');open(d+'MVI_0413.srt','w').write(''.join(f"{i+1}\n{f(k(q['t0']))} --> {f(k(W_[i+1]['t0']) if i<4 else 40)}\n{' '.join(z['w'] for z in W_[:i+1])}\n\n" for i,q in enumerate(W_)))
    v=Mpv(d+'MVI_0413.mp4',x,y,w,h);K['mpv']=v;H['vlc']=v.h;front(v.h);v.go(R0);time.sleep(.5);shot('mpv')
    for t in(33.2,33.7,34.1):v.go(t);shot(f'mpv{t}');print(t,v('get_property','sub-text'))
    v.go(R0)
RAMEN='https://www.wikihow.com/Make-Ramen-Noodles-in-the-Microwave'
# puts the caret right before a word of the article, as a click there would; Ctrl+F searches on from it
CARET='''window.caret=(re,n)=>{const T=document.createTreeWalker(document.querySelector('#bodycontents')||document.body,4);let k=0,x;while(x=T.nextNode()){const e=x.parentElement;if(e.closest('script,style,noscript')||!e.getClientRects().length)continue;const m=re.exec(x.data);if(m&&k++==n){getSelection().collapse(x,m.index);const r=document.createRange();r.setStart(x,m.index);r.setEnd(x,m.index+m[0].length);const b=r.getBoundingClientRect();return [b.left,b.top,b.width,b.height,e.tagName,e.className,x.data.slice(Math.max(0,m.index-50),m.index+60)]}}return null};document.documentElement.style.scrollBehavior='auto';1'''
SPOT={'getting':('/Getting/',-1),'high':('/high(?= for)/',0),'from':('/from the microwave/',0)}
def spot(w):
    q,n=SPOT[w]
    if n<0:n=GET[0]
    return K['mw'].js(f'caret({q},{n})')
GET=[0]
def mw(x=430,y=70,w=1400,h=890):
    H['mw']=chrome(RAMEN,x,y,w,h,port=9333,extra=['--force-device-scale-factor=2','--disable-smooth-scrolling','https://www.wikihow.com/Fall-Asleep']);time.sleep(6);c=K['mw']=Cdp(9333,'Ramen');front(H['mw']);c('Page.enable');c('Page.bringToFront');time.sleep(1);[(key(0x11,0xBB),time.sleep(.3)) for _ in range(2)];time.sleep(1.5);c.js(CARET)
    for n in range(6):
        r=c.js(f'caret(/Getting/,{n})');print('getting',n,r)
        if isinstance(r,list) and r[3]>0 and r[4] in('H3','H2','SPAN','DIV'):GET[0]=n
    for q in SPOT:print(q,spot(q))
    print('page',c.js('[innerWidth,innerHeight,devicePixelRatio,document.title]'));shot('mw0');key(0x11,ord('F'));time.sleep(.8)
    for q in('getting','high','from the microwave'):
        spot(q.split()[0]);key(0x11,ord('A'));tkey(q,.05);time.sleep(.8);shot('mw_'+q.split()[0])
    key(0x11,ord('A'));key(8);time.sleep(.3);spot('getting');c.js('scrollBy(0,-300)')
