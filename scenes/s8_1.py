# choco=irfanview setup=
# frames 8442-8682 (140.70-144.70): 5 AM on other people's webcams. The music stutters: stop, burst, stop, burst, stop.
import sys;sys.path[:0]=['.','scenes']
from lib import *
import glob,threading,urllib.request
from PIL import ImageOps
T0=time.time();F=lambda n:n/60
A0,H1,S1,H2,S2,Z=8442,8462,8511,8571,8644,8682          # measured in the mix: attacks at 8462 and 8571, sound gone at 8511 and 8644
# ---------------------------------------------------------------- windows
def mv(h,x,y):u.SetWindowPos(h,None,int(x)-7,int(y),0,0,0x15)
def size(h,x,y,w,ht):u.SetWindowPos(h,None,int(x)-7,int(y),int(w)+14,int(ht)+7,0x14)
def show(h):u.SetWindowPos(h,W.HWND(-1),0,0,0,0,0x53);u.SetWindowPos(h,W.HWND(-2),0,0,0,0,0x53)
def hide(h):u.ShowWindow(h,0)
def rect(h):r=W.RECT();u.GetWindowRect(h,C.byref(r));return r.left+7,r.top,r.right-r.left-14,r.bottom-r.top-7
ON=set()
def put(h,x,y):mv(h,x,y);ON.add(h);show(h)
def off(keep=()):
    for h in list(ON):
        if h not in keep:ON.discard(h);hide(h)
# ---------------------------------------------------------------- pages
def cam(n):
    """this cam at five in the morning: today's picture if there is one yet"""
    for d in(25,24):
        for m in('00','10'):
            q=f'https://www.foto-webcam.eu/webcam/{n}/2026/12/{d}/05{m}'
            try:
                if len(urllib.request.urlopen(urllib.request.Request(q+'_la.jpg',headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read())>8000:print('cam',n,d,m);return q
            except Exception:pass
    print('NOCAM',n);return f'https://www.foto-webcam.eu/webcam/{n}/'
IR='https://iris.noncd.db.de/wbt/js/index.html?bhf=%s&mocktime=2612250505'
PAGES=dict(square=(cam('luisenplatz'),1120,800),harbour=(cam('husum-hafenklappbruecke'),1080,770),town=(cam('bludenz'),900,660),village=(cam('erpfendorf'),900,660),abbey=(cam('fuerstenfeld'),860,640),beach=(cam('norderney'),900,660),city=(cam('darmstadt-west'),860,640),
 berlin=(IR%'BLS',1080,640),hamburg=(IR%'AH',940,560),olten=('https://search.ch/timetable/Olten?date=25.12.2026&time=05:05',820,760),wien=('https://fahrplan.oebb.at/bin/stboard.exe/en?input=Wien%20Hbf&boardType=dep&time=05:05&date=25.12.2026&start=yes',900,720),
 yt=('https://www.youtube.com/results?search_query=train+station+live+cam&sp=EgJAAQ%253D%253D',1060,760),ice=('https://umferdin.is/en',900,620))
def web():
    k=r'SOFTWARE\Policies\Google\Chrome'
    for n,v in dict(TranslateEnabled=0,PasswordManagerEnabled=0,DefaultNotificationsSetting=2,DefaultGeolocationSetting=2).items():reg(k,n,v,root=winreg.HKEY_LOCAL_MACHINE)
    o={}
    for n,(q,w,h) in PAGES.items():
        try:o[n]=chrome(q,80,40,w,h,port=9333,extra=('--disable-features=Translate,PrivacySandboxSettings4,CalculateNativeWinOcclusion','--disable-backgrounding-occluded-windows','--disable-renderer-backgrounding'))
        except SystemExit:print('NOWEB',n)
    time.sleep(12)
    page('search.ch',"[...document.querySelectorAll('button')].filter(b=>/reject all/i.test(b.innerText)).map(b=>b.click()).length");return o
def page(match,*js):
    """run js in every open page whose address has match"""
    import websocket
    for q in json.load(urllib.request.urlopen('http://127.0.0.1:9333/json')):
        if q['type']=='page' and match in q['url']:
            try:
                w=websocket.create_connection(q['webSocketDebuggerUrl'],timeout=20)
                for i,j in enumerate(js):
                    if i:time.sleep(5)
                    w.send(json.dumps(dict(id=i+1,method='Runtime.evaluate',params=dict(expression=j,returnByValue=True))))
                    while (m:=json.loads(w.recv())).get('id')!=i+1:pass
                    print('PAGE',match,str(m.get('result',{}).get('result',{}))[:120])
                w.close()
            except Exception as e:print('PAGE',match,repr(e)[:200])
# ---------------------------------------------------------------- pictures
def pictures(n):
    """snapshots saved during the night, each in its own IrfanView, sized like its picture"""
    P=DESK+r'\someone like you';os.makedirs(P,exist_ok=True);st=json.load(open('assets/s8/stock.json'));o=[]
    L=[f.replace('\\','/') for f in sorted(glob.glob('assets/like/*.jpg'))];L=[f for f in L if st.get(f)!=os.path.getsize(f)];R=random.Random(11);R.shuffle(L);L=L[:n]
    for f in L:q=P+'\\'+os.path.basename(f);im=ImageOps.exif_transpose(Image.open(f)).convert('RGB');im.thumbnail((1024,1024));im.save(q,quality=88);o.append((q,im.width/im.height))
    d=r'C:\Users\sui\iv';os.makedirs(d,exist_ok=True);open(d+r'\i_view64.ini','w').write('[Viewing]\nFitWindowOption=2\nShowFullScreenName=0\n[WinPosition]\nMaximized=0\nWidth=460\nHeight=360\n')
    iv=next(p for p in(r'C:\Program Files\IrfanView\i_view64.exe',r'C:\Program Files (x86)\IrfanView\i_view32.exe') if os.path.exists(p));old={z[0] for z in wins()}
    for f,_ in o:subprocess.Popen([iv,f,'/hide=7',f'/ini={d}\\','/pos=(100,100)']);time.sleep(.14)
    e=time.time()+60
    while time.time()<e and len([z for z in wins() if z[0] not in old and 'IrfanView' in z[2]])<len(o):time.sleep(.3)
    r={z[2].split(' - ')[0].lower():z[0] for z in wins() if z[0] not in old and 'IrfanView' in z[2]};h=[]
    for f,k in o:
        q=r.get(os.path.basename(f).lower())
        if q:a=math.sqrt(R.choice((90000,130000,190000,300000))*k);size(q,100,100,a,a/k+31);h.append(q)
    time.sleep(1.5);[hide(q) for q in h];print('pictures',len(h),'of',n);return h
# ---------------------------------------------------------------- consoles
FIND='''import os, sys, random
from PIL import Image

pics = r"C:\\Users\\sui\\Desktop\\someone like you"

def dhash(path):
    im = Image.open(path).convert("L").resize((17, 16))
    p = list(im.getdata())
    return [p[r*17+c] > p[r*17+c+1] for r in range(16) for c in range(16)]

you = dhash(sys.argv[1])
files = os.listdir(pics)
while True:
    random.shuffle(files)
    for f in files:
        h = dhash(os.path.join(pics, f))
        same = sum(a == b for a, b in zip(you, h)) / 256
        print(f"{f:<28.28} {same:.3f}  {'maybe' if same > .62 else 'no'}", flush=True)
'''
def consoles():
    d=r'C:\Users\sui\Documents';open(d+r'\find_you.py','w').write(FIND);pic=DESK+r'\someone like you';y=ImageOps.exif_transpose(Image.open('assets/you/IMG_0740.jpg')).convert('RGB');y.thumbnail((1024,1024));y.save(d+r'\IMG_0740.jpg')
    h=r'C:\Windows\System32\drivers\etc\hosts'
    if 'sui' not in open(h).read():open(h,'a').write('\n192.168.1.77 you #sui\n')
    D=dict(find=(f'"{sys.executable}" find_you.py IMG_0740.jpg','python  find_you.py IMG_0740.jpg',d,900,520,26),ping=('cmd /k ping you -t -w 150','ping  you -t',r'C:\Users\sui',800,420,26),tree=(r'cmd /k "for /l %i in (0,0,1) do @tree /f C:\Users\sui\Desktop"','tree  /f',r'C:\Users\sui',760,600,20),
     robo=(f'cmd /k "for /l %i in (0,0,1) do @robocopy "{pic}" C:\\Users\\sui\\Documents\\backup /e /is /njh"','backup.bat',d,860,520,18),dirs=(r'cmd /k "for /l %i in (0,0,1) do @dir /s C:\Users\sui\Desktop"','dir  /s',r'C:\Users\sui',900,560,20));o={}
    for n,(c,t,w,ww,hh,f) in D.items():
        try:q=console(c,t,100,100,ww,hh,font=f,cwd=w);hide(q);alpha(q,1);o[n]=q
        except BaseException as e:print('NOCON',n,repr(e)[:300])
    return o
# ---------------------------------------------------------------- the one dialog: what Windows says to Win+R, you
def nobody():
    b={z[0] for z in wins()};subprocess.Popen('cmd /c start you',creationflags=0x8000000);e=time.time()+15;h=None
    while time.time()<e and not h:time.sleep(.1);h=next((z[0] for z in wins() if z[0] not in b and z[1]=='#32770'),None)
    if h:time.sleep(.4);print('dialog',rect(h));hide(h)
    else:print('NO DIALOG',[z for z in wins() if z[0] not in b])
    return h
_mg=C.WinDLL('Magnification');_mg.MagInitialize();_mg.MagSetFullscreenTransform.argtypes=[C.c_float,C.c_int,C.c_int];ZM=[1,0,0]
def zoom(k,cx=960,cy=540):
    """Windows' own full-screen Magnifier, k times, around cx,cy"""
    w,h=1920/k,1080/k;x,y=int(min(max(cx-w/2,0),1920-w)),int(min(max(cy-h/2,0),1080-h));print('zoom',k,x,y,_mg.MagSetFullscreenTransform(k,x,y));ZM[:]=k,x,y
import lib
_mv,_di=lib.move,u.DrawIconEx
lib.move=lambda x,y:_mv(ZM[1]+x/ZM[0],ZM[2]+y/ZM[0])                     # the pointer is drawn where the magnified screen shows it, and as large
def _icon(dc,x,y,h,cx,cy,*a):return _di(dc,x,y,h,32*ZM[0],32*ZM[0],*a) if ZM[0]>1 else _di(dc,x,y,h,cx,cy,*a)
u.DrawIconEx=_icon
class Herds:
    """the flock in the bursts, one sheep in the stops"""
    def __init__(s,crowd,solo,stops):s.c,s.o,s.stops=crowd,solo,stops;s.was=None
    def draw(s,t):
        k=any(F(a)-1e-6<=t<F(b)-1e-6 for a,b in s.stops)
        if k!=s.was:s.was=k;u.ShowWindow(W.HWND(s.c.l.h),0 if k else 4);u.ShowWindow(W.HWND(s.o.l.h),4 if k else 0)
        (s.o if k else s.c).draw(t)
# ---------------------------------------------------------------- prepare
ic=desktop();clock('05:05',25);N=nobody();P=pictures(44);K=consoles();H=web();G={**H,**K}
def second(n):k32.SetLocalTime((W.WORD*8)(2026,12,0,25,5,5,n,0))          # the boards count from the PC's clock: keep them on 05:05 for the whole take
for b in('bhf=BLS','bhf=AH'):second(2);page(b,'location.reload()',"history.replaceState(null,'',location.pathname+'?bhf='+new URLSearchParams(location.search).get('bhf'));document.body.innerText.slice(0,60)")
for h in H.values():hide(h)
for z in wins():
    if z[0] not in{*P,*G.values(),N} and z[1] not in('Shell_TrayWnd','Progman','WorkerW','mvlayer','ApplicationFrameWindow','Windows.UI.Core.CoreWindow') and z[3][2]>20:print('STRAY',z[:3]);hide(z[0])
print('ready',round(time.time()-T0),{k:rect(v) for k,v in G.items()},flush=True)
s=Show(F(A0),F(Z))
def wave(f,L,wait=.7):
    """everything in L=[(window,x,y)] in one frame, the last one in front"""
    def go():
        for h,x,y in L:
            h=G.get(h) if isinstance(h,str) else h
            if h:put(h,x,y)
        time.sleep(wait)
    s.at(F(f),go,.1)
R=random.Random(5)
def snaps(a,b,seed):
    """pictures a..b thrown over the screen, spread out (each lands far from the last ones)"""
    r=random.Random(seed);Q=[];o=[]
    for h in P[a:b]:
        _,_,w,ht=rect(h);c=[(r.uniform(-60,1980-w),r.uniform(-20,1060-ht)) for _ in range(24)];p=max(c,key=lambda q:min([math.dist((q[0]+w/2,q[1]+ht/2),z) for z in Q[-6:]] or[1]));Q.append((p[0]+w/2,p[1]+ht/2));o.append((h,*p))
    return o
def pour(a,b,L):
    """one window after another between two frames"""
    for i,x in enumerate(L):wave(round(a+(b-a)*i/len(L)),[x],.12)
# burst 1: 49 frames, hits at 8462 8475 8484 8491 8498 8506
wave(H1,[('town',-50,-6),('village',1080,-10),('beach',-90,420),('city',1130,440),('square',400,130)],.8)
pour(H1+4,8475,snaps(0,4,1))
wave(8475,[('tree',-20,60),('find',1060,560),('berlin',330,300)],.6)
pour(8478,8484,snaps(4,7,2))
wave(8484,snaps(7,15,3))
wave(8491,[('yt',840,-8),('ping',-30,640),('olten',150,70)],.6)
wave(8498,snaps(15,24,4))
pour(8501,8506,[('robo',1040,-10),('dirs',-40,330)])
wave(8506,[('abbey',620,30),('hamburg',980,470),*snaps(24,28,6)],.6)
# stop: one cam, a harbour, nobody
def alone(h,x,y):
    def go():
        if h:put(h,x,y)
        off({h});time.sleep(.6);sweep(h)
    return go
def sweep(h=None):
    """link previews and tooltips Chrome leaves behind when its window goes"""
    for z in wins():
        if z[0]!=h and (z[1].startswith('Chrome_WidgetWin') or z[1]=='tooltips_class32'):hide(z[0])
s.at(F(S1),alone(G.get('harbour'),420,130),.1)
# burst 2: 73 frames, hits at 8571 8600 8611 8630 8640
wave(H2,[('wien',-60,300),('ice',1090,-20),('yt',900,360),('hamburg',-70,-12),*snaps(0,16,7)],.8)
pour(H2+3,8600,[*snaps(16,24,8),('find',560,250),*snaps(24,28,9)])
wave(8600,[('tree',1190,-16),('berlin',-40,-14),('olten',1010,330),('ping',300,650)],.6)
pour(8602,8611,snaps(28,32,10))
wave(8611,[('dirs',-60,520),('robo',1100,560),('square',380,110),*snaps(32,44,11)],.6)
pour(8613,8630,[('village',-80,40),*snaps(0,4,12),('city',1140,60),*snaps(4,8,13)])
wave(8630,[('find',40,30),('tree',1130,420),('beach',540,360),*snaps(8,22,14)],.6)
pour(8632,8640,snaps(22,26,15))
wave(8640,snaps(26,44,16),.6)
# stop: Windows cannot find 'you'
# the dialog's own text is 12 px and follows no font setting, so sui uses Windows' Magnifier: 200% at the stop, 300% on the kick at 8654
_,_,w,ht=rect(N) if N else (0,0,539,125);DX,DY=475,860
s.at(F(S2),alone(N,DX-w/2,DY-ht/2),.1);s.at(F(S2),lambda:zoom(2,480,810),.15);s.at(F(S2+10),lambda:zoom(3,DX,860),.15)
ok=((DX+w/2-64-155)*3,(DY+ht/2-26-680)*3)                    # on the magnified screen
for f in(S1+2,S1+5,S1+12):s.at(F(f),lambda:sweep(G.get('harbour')),.02)
for f in(S2+2,S2+5,S2+12):s.at(F(f),lambda:sweep(N),.02)
s.at(F(A0),lambda:clock('05:05',25))
s.cursor([(F(A0),975,985),(F(H1),975,985),(F(8476),700,660),(F(8490),1290,610),(F(8502),870,360),(F(S1),1580,640),(F(8526),1580,640),(F(8550),1541,702),(F(8564),1546,697),(F(H2),1546,697),(F(8584),460,330),(F(8599),1500,250),(F(8612),1240,760),(F(8628),620,640),(F(8643),1010,500),(F(8653),1010,500),(F(8654),1050,330),(F(8657),1050,330),(F(8672),ok[0]+16,ok[1]+12),(F(8678),*ok),(F(Z),*ok)])
s.add(Herds(Sheep(lambda t:int(60+max(0,t-140)*10)),Sheep(lambda t:1,mode=lambda t,i:'sit'),[(A0,H1),(S1,H2),(S2,Z)]),Mark());s.run();zoom(1)
