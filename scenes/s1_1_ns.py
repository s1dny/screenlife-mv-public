# choco=vlc
"""0 - 10.6: locked PC, wrong password, and the evening that was already going on"""
from s1_lib import *
from lib import _k,_m
T0,T1=0,636/60;END=2.19
# --- Steam's own updater, held at the start of its download
def steam_install():
    subprocess.run(['curl.exe','-fsSL','--retry','4','-o','steam.exe','https://cdn.fastly.steamstatic.com/client/installer/SteamSetup.exe']);subprocess.run(['steam.exe','/S'],timeout=90)
nt=C.WinDLL('ntdll');nt.NtSuspendProcess.argtypes=nt.NtResumeProcess.argtypes=[W.HANDLE];k32.OpenProcess.restype=W.HANDLE
class Slow:
    """a real program allowed to run k/60 s per video frame, so its own clock matches the film's"""
    def __init__(s,h,k,a,b):p=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(p));s.p=k32.OpenProcess(0x1F0FFF,False,p.value);s.k,s.a,s.b=k,a,b;nt.NtSuspendProcess(s.p)
    def draw(s,t):
        if s.a<=t<s.b:nt.NtResumeProcess(s.p);time.sleep(s.k/60);nt.NtSuspendProcess(s.p)

TODO=r'C:\Users\sui\Desktop\todo.txt'
desk();clock('23:40')
open(TODO,'w').write('laundry\ncall landlord re heater\nreturn library books (3)\nusps - where is my package\numbrella (not mine)\nbuy lightbulb\n')
# --- windows
VB=(1110,470,740,500)
vlc=app([r'C:\Program Files\VideoLAN\VLC\vlc.exe','--start-time=2700','--no-video-title-show','--no-qt-privacy-ask','--no-qt-updates-notif','--qt-continue=0','--no-audio','--no-sub-autodetect-file',os.path.abspath('assets/s1_1/Santa Claus Conquers the Martians (1964).mp4')],'VLC',*VB);time.sleep(4);place(vlc,*VB);front(vlc);time.sleep(.5);key(0x20);time.sleep(1);sh('prep_vlc')   # play first, then pause: --start-paused never draws a picture
U=['https://www.xmasclock.com/','https://www.noradsanta.org/en/map','https://www.youtube.com/results?search_query=how+to+bleed+a+radiator','https://seattle.craigslist.org/search/zip#search=1~gallery~0~0','https://tools.usps.com/go/TrackConfirmAction_input','https://en.wikipedia.org/wiki/Counting_sheep']
CB=(40,28,1240,900)
ch_=chrome(U[0],*CB,port=9455,extra=['--force-device-scale-factor=1.5'],tabs=U[1:]);time.sleep(8)
def act(m):
    i=next((x['id'] for x in json.load(urllib.request.urlopen('http://127.0.0.1:9455/json')) if x['type']=='page' and m in x['url']),None);print('tab',m,i)
    if i:urllib.request.urlopen(f'http://127.0.0.1:9455/json/activate/{i}').read()
def page(m,code,wait=3):
    act(m);time.sleep(wait);j=cdp(9455,m,10);print(m,j(code));time.sleep(.5);return j
T(page,'noradsanta',"(()=>{const b=[...document.querySelectorAll('button,a')].find(b=>/^(reject|decline|deny)/i.test(b.innerText.trim()));b&&b.click();return b&&b.innerText})()",12)
T(page,'youtube',"1");T(page,'craigslist',"1",6);T(page,'usps',"1")
T(page,'wikipedia',"(()=>{const b=[...document.querySelectorAll('button,a,div')].filter(b=>/close|frb-close|cn-close/i.test((b.className||'')+(b.id||'')+(b.getAttribute('aria-label')||''))&&b.offsetParent);b.slice(0,3).forEach(b=>b.click());scrollTo(0,0);return b.length})()",4)
xj=T(page,'xmasclock',"""(()=>{const D=Date;window.__t=new D(2026,11,24,23,40,9).getTime();window.Date=class extends D{constructor(...a){if(a.length)super(...a);else super(window.__t)}static now(){return window.__t}};scrollTo(0,0);return 1})()""",2)
NB=(1262,46,626,436)
no=app(['notepad.exe',TODO],'todo',*NB);front(no);key(0x11,0x23);time.sleep(.3)
st=None
try:
    raise RuntimeError('no steam');e=time.monotonic()+20
    while time.monotonic()<e and not st:st=u.FindWindowW('BootstrapUpdateUIClass',None);time.sleep(.02)
    time.sleep(1.1);alpha(st,0);u.SetWindowPos(st,None,800,560,0,0,0x15);time.sleep(.1);slow=Slow(st,1.4,3.6,10.3)
except BaseException as x:print('STEAM',repr(x))
front(vlc);front(ch_);front(no);time.sleep(1);sh('prep')
# --- the film
s=Show(T0,T1);s.add(Mark(),Visualizer())
sp=Sheep(n=lambda t:0);X,Y,_f,_fl,_o=Sheep().at(0,T1);D_=X+34
sp.put(8.12,8.86,D_,lambda t:-64+(Y+64)*min(1,(t-8.12)/.74)**2,[42,42,43,43],12).put(8.86,9.1,D_,Y,[49],8).put(9.1,9.2,D_,Y,[13],8).put(9.2,9.66,D_,Y,[99,100],7).put(9.66,9.9,D_,Y,[12,6],8).put(9.9,T1+.1,lambda t:X+34*(T1-t)/(T1-9.9),Y,[2,3],6)
s.add(sp,Nag())
if st:s.add(slow)
L=Film('lock',[(0,6.5),(.70,7.0),(.72,8.5),(.88,11.95),(1.2,13.9),(1.25,14.3),(1.62,14.5),(1.63,19.5),(1.72,21.95),(2.1,23.9),(99,24)]);L.d='assets/s1_1/lock/';L.I=[(float(l.split()[1]),l.split()[0]) for l in open(L.d+'index.txt') if l.strip()]
s.post(0,END,L.at(0,END,lambda t:ease(min(1,t/.4))))
hidecur(s,lambda t:t<END+.02)
for i in range(6):s.at(END+i,lambda i=i:xj and xj(f'window.__t=new Date(2026,11,24,23,40,{11+i}).getTime()'),.02)
A=r'assets/s1/chat/'
s.toast(2.45,'mom','did you eat',dur=1.55,app='Element',icon=A+'a_mom.jpg')
s.at(2.85,lambda:front(no),.03);s.type('eat something',2.95,3.5)
if st:s.open(3.65,st)
s.toast(4.3,'pharmacy','Merry Christmas! Your prescription is ready for pickup (3rd reminder)',dur=1.7,app='Messages')
s.at(4.6,lambda:front(ch_),.05)
for t in(4.75,5.48,6.21,6.94,7.3,8.04):s.at(t,lambda:key(0x11,0x57),.25)
s.toast(6.35,'Kuba','gn. train to my parents at 6. why did i do this',dur=1.6,app='Messages')
s.toast(8.5,'dave (flat 6)','theres a parcel here for you. since monday',dur=1.7,app='Messages')
def cutline():front(no);click(1700,252);key(0x24);key(0x10,0x23);key(0x2e);key(0x2e)
s.at(9.75,cutline,.15)
PX,PY=D_+34,Y+30
s.cursor([(END,1010,610),(2.75,1480,360),(3.5,1420,400),(4.1,1030,640),(4.6,300,66),(4.75,248,58),(5.48,250,60),(6.0,560,330),(6.8,262,62),(7.3,248,58),(8.0,250,60),(8.6,PX+90,PY-150),(9.05,PX+6,PY-14),(9.15,PX,PY),(9.3,PX+3,PY-3),(9.7,1690,256),(9.9,1700,252),(10.12,1500,330),(10.45,112,948),(10.52,115,942)])
s.click(9.17,PX,PY)
for t,h in((10.2,no),(10.24,vlc),(10.28,st)):h and s.close(t,h,d=.07)
s.run()
subprocess.run('taskkill /f /im steam.exe & taskkill /f /im vlc.exe',shell=True,capture_output=True)
