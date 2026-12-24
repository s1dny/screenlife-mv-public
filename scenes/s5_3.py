# choco=libreoffice-fresh winmerge setup=scenes/s5_3_setup.py
# 95.00-97.93: v7 our house in Luanti, v8 halloween photos in mpv; the sheet, the alarm and the diary of s5_2 are still open behind
import sys;sys.path.insert(0,".");sys.path.insert(0,"scenes")
from lib import *;from lib import _m,_k
from lib import out as outq
EXT={0x21,0x22,0x23,0x24,0x25,0x26,0x27,0x28,0x2e};UP,DOWN,LEFT,RIGHT,HOME,END,ENTER,TAB,ESC,CTRL,SHIFT=0x26,0x28,0x25,0x27,0x24,0x23,13,9,27,17,16
def sk(*v):
    for x in v:_k(x,u.MapVirtualKeyW(x,0),1 if x in EXT else 0)
    for x in v[::-1]:_k(x,u.MapVirtualKeyW(x,0),2|(1 if x in EXT else 0))
def say(t,d=.02):
    for c in t:ch(c);time.sleep(d)
def dump(tag):
    print('--',tag,[z for z in wins() if z[2]])
def cdp(port):
    import urllib.request,websocket
    tb=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page'][0];ws=websocket.create_connection(tb['webSocketDebuggerUrl'],timeout=60);n=[0]
    def f(m,**p):
        n[0]+=1;ws.send(json.dumps(dict(id=n[0],method=m,params=p)))
        while 1:
            r=json.loads(ws.recv())
            if r.get('id')==n[0]:return r.get('result')
    f.js=lambda e:f('Runtime.evaluate',expression=e,awaitPromise=True,returnByValue=True)['result'].get('value');return f
DOC=r'C:\Users\sui\Documents';PIC=r'C:\Users\sui\Pictures';DL=r'C:\Users\sui\Downloads'
def downloads(x,y,w,h):
    """Explorer on a downloads folder nobody has ever cleaned"""
    os.makedirs(DL,exist_ok=True)
    for n,k,d in(('npp.8.6.2.Installer.x64.exe',4700,300),('winrar-x64-701.exe',3900,280),('ChromeSetup (3).exe',10600,210),('VID_20260214_1.mp4',41800,190),('lease (unsigned).pdf',210,175),('IMG_0611.jpg',2300,170),('5496434649.jpg',97,1),('payslip_1130.pdf',88,20),('payslip_1130 (1).pdf',88,20),('WinMerge-2.16.44-x64-Setup.exe',9900,3),('noodles.gif',1800,12),('statement_nov.csv',14,22),('halloween 2019.zip',28700,0),('Unconfirmed 480213.crdownload',2200,0)):
        p=DL+'\\'+n;open(p,'wb').write(os.urandom(1024)*k);m=1798130000-d*86400-random.Random(n).randrange(80000);os.utime(p,(m,m))
    o=explorer(DL,x,y,w,h,view=4);alpha(o,1);return o
def notes(x,y,w,h,text='- sleep\n- reply to mom\n- bins (wed)\n- charger\n- stop\n',name='to do.txt'):
    p=DOC+'\\'+name;open(p,'w').write(text);return app(['notepad.exe',p],'Notepad',x,y,w,h)
class Flock(Sheep):
    """the shared flock; sheep in the air pass behind the windows in s.win=[(open time,hwnd)], so they never cross a lyric"""
    win=()
    def draw(s,t):
        s.cut=[]
        for a,h in s.win:
            if h and t>=a:r=W.RECT();u.GetWindowRect(h,C.byref(r));s.cut.append((r.left+7,r.top,r.right-7,r.bottom-7))
        super().draw(t)
    def _blit(s,x,y,fr,fl,op=1):
        if y>=s.G-s.sz-1:return super()._blit(x,y,fr,fl,op)
        X,Y=round(x),round(y);x0,y0,x1,y1=max(0,X),max(0,Y),min(1920,X+s.sz),min(s.G,Y+s.sz)
        if x1<=x0 or y1<=y0:return
        p,m=s.sp[fr][1 if fl else 0];m=m[y0-Y:y1-Y,x0-X:x1-X].copy()
        for a,b,c,d in s.cut:m[max(0,b-y0):max(0,d-y0),max(0,a-x0):max(0,c-x0)]=False
        np.copyto(s.l.px[y0:y1,x0:x1],p[y0-Y:y1-Y,x0-X:x1-X],where=m);b=s.bb;s.bb=(min(b[0],x0),min(b[1],y0),max(b[2],x1),max(b[3],y1))
def flockw(win,burn=None):f=Flock(mode=None if burn is None else lambda t,i:'burn' if t>=burn+(i*7%16)*.05 else None);f.win=win;return f
def words(s,V,a,b,first=False,settle=.012):
    """type words a..b of a line, each across its sung span"""
    for i in range(a,b):
        w=V[i];x=('' if i==a else ' ')+w['w'];nx=V[i+1]['t0'] if i+1<len(V) else w['t1']+.1;d=max(.004,min((w['t1']-w['t0'])*.75,(nx-w['t0'])*.9)/len(x))
        for j,c in enumerate(x):s.at(w['t0']-.02+j*d,lambda c=c:ch(c),settle)
# --- paint
def paint(x,y,w,h,text=None):
    k=r'Software\Microsoft\Windows\CurrentVersion\Applets\Paint\Text';reg(k,'TypeFaceName','Arial',1);reg(k,'PointSize',48);reg(k,'Bold',1)
    im=Image.new('RGB',(960,800),'white');c=Image.open('assets/s5_3/corgi.jpg').convert('RGB');im.paste(c.resize((960,720),3),(0,100));p=PIC+'\\Untitled.png';im.save(p)
    return app(['mspaint.exe',p],'- Paint',x,y,w,h)
# --- WinMerge
def winmerge(x,y,w,h,done=False):
    R=r'Software\Thingamahoochie\WinMerge'
    for n,v in dict(Specified=1,Height=0xffffffd8,Weight=400,PitchAndFamily=49,CharSet=0,PointSize=30,Quality=5).items():reg(R+r'\Font',n,v)
    reg(R+r'\Font','FaceName','Consolas',1)
    for n,v in dict(AutomaticRescan=1,ViewLineNumbers=0,WordWrap=0).items():reg(R+r'\Settings',n,v)
    d=DOC+'\\diary';os.makedirs(d,exist_ok=True)
    W1='mon  noodles, bed 5.10\ntue  noodles, bed 4.40\nwed  bins\nthu  noodles\nfri  walked to station\nsat  noodles, bed 5.30\nsun  -\n'
    open(d+'\\week 51.txt','w').write(W1);open(d+'\\week 52.txt','w').write(W1+("\nisn't that sweet\nsame shit we did last week" if done else ''))
    exe=next(p for p in(r'C:\Program Files\WinMerge\WinMergeU.exe',os.path.expandvars(r'%LOCALAPPDATA%\Programs\WinMerge\WinMergeU.exe')) if os.path.exists(p))
    m=app([exe,'/u','/wl',d+'\\week 51.txt',d+'\\week 52.txt'],'WinMergeWindow',x,y,w,h);time.sleep(3);place(m,x,y,w,h);return m
# --- LibreOffice
LO=r'C:\Program Files\LibreOffice\program\soffice.exe'
def lo_profile():
    p=r'C:\Users\sui\lo\user';os.makedirs(p,exist_ok=True)
    I=lambda path,n,v:f'<item oor:path="/org.openoffice.{path}"><prop oor:name="{n}" oor:op="fuse"><value>{v}</value></prop></item>'
    x=[I('Office.Common/Misc','ShowTipOfTheDay','false'),I('Office.Common/Misc','FirstRun','false'),I('Setup/Office','ooSetupInstCompleted','true'),I('Setup/Product','LastTimeGetInvolvedShown','1798000000'),I('Setup/Product','LastTimeDonateShown','1798000000'),I('Setup/Product','ooSetupLastVersion','99.9'),I('Setup/Product','WhatsNew','false'),I('Setup/Product','WhatsNewDialog','false')]
    x+=[I('Office.Common/AutoCorrect',n,'false') for n in('CapitalAtStartSentence','TwoCapitalsAtStart','UseReplacementTable','CorrectAccidentalCapsLock')]
    open(p+r'\registrymodifications.xcu','w',encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?>\n<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'+''.join(x)+'</oor:items>')
def budget(x,y,w,h):
    subprocess.run([sys.executable,'-m','pip','install','-q','openpyxl']);import openpyxl;from openpyxl.styles import Font,Alignment
    lo_profile();b=openpyxl.Workbook();s=b.active;s.title='dec';s.sheet_view.zoomScale=270
    D=lambda n:datetime.date(2026,12,n)
    for r in(['date','what','$','notes'],[D(1),'rent',1450],[D(3),'internet',55],[D(9),'atm',200],[D(12),'dinner, table for 2',64.5],[D(12),'uber home',18.2],[D(19),'noodles x12',21.6],[D(23),'charger',35,'cat chewed it'],[None],['total',None,'=SUM(C2:C8)']):s.append(r)
    for r in range(2,9):s.cell(r,1).number_format='d mmm';s.cell(r,1).alignment=Alignment(horizontal='left');s.cell(r,3).number_format='0.00'
    s['C10'].number_format='0.00'
    for c in s[1]:c.font=Font(name='Calibri',size=11,bold=True)
    for c,v in dict(A=8.5,B=19,C=9.5,D=29).items():s.column_dimensions[c].width=v
    for n in('nov','oct','sep'):b.create_sheet(n)
    s.sheet_view.selection[0].activeCell=s.sheet_view.selection[0].sqref='D4';p=DOC+'\\spending dec.xlsx';b.save(p)
    a=app([LO,'-env:UserInstallation=file:///C:/Users/sui/lo','--norestore','--nologo','--nofirststartwizard',p],'spending dec',x,y,w,h);time.sleep(4);place(a,x,y,w,h);return a
# --- alarm site
def vclock(x,y,w,h,port=9471):
    a=chrome('https://vclock.com/',x,y,w,h,port=port,extra=['--force-device-scale-factor=1.25']);time.sleep(4);c=cdp(port);front(a)
    for _ in range(6):sk(CTRL,0xBB);time.sleep(.3)                              # 200 %, as with ctrl and +
    print(c.js("document.querySelector('#btn-set-alarm').click();document.title"));time.sleep(1.2)
    print(c.js("(()=>{const g=(i,n)=>{const e=document.querySelector(i);e.selectedIndex=n;e.dispatchEvent(new Event('change',{bubbles:true}))};g('#edt-hour',6);g('#edt-minute',30);const t=document.querySelector('#edt-title');t.scrollIntoView({block:'center'});t.focus();t.select();const r=t.getBoundingClientRect();return JSON.stringify([r.x,r.y,r.width,r.height,innerWidth,innerHeight,devicePixelRatio])})()"));time.sleep(2);return a,c
def viewer(x,y,w,h):
    """mpv on the photo folder, its on-screen text set to the file name"""
    P=PIC+'\\halloween 2019';os.makedirs(P,exist_ok=True)
    for i,n in enumerate(SNAPS):p=P+'\\'+n;shutil.copy('assets/s5_3/party/'+n,p);m=1572555000+i*900;os.utime(p,(m,m))
    a=app([r'C:\mpv\mpv.exe','--no-config','--image-display-duration=inf','--force-window=immediate','--keep-open=always','--vo=gpu','--gpu-context=d3d11','--d3d11-warp=yes','--d3d11-flip=no','--no-osc','--osd-level=1','--osd-msg1=${filename}','--osd-scale-by-window=no','--osd-font=Segoe UI','--osd-bold=yes','--osd-font-size=76','--osd-border-size=4','--no-keepaspect-window',f'--geometry={w}x{h-30}+{x}+{y}','--cursor-autohide=no']+[P+'\\'+n for n in SNAPS],'- mpv',x,y,w,h);time.sleep(2);place(a,x,y,w,h);return a
def nx():sk(ENTER)                                                             # mpv: Enter = next file
def limit(sec):
    """a stuck program must not cost the run: say where it stuck, put the clock back, stop"""
    import faulthandler,atexit
    def f():time.sleep(sec);print('TIME LIMIT',flush=True);faulthandler.dump_traceback(all_threads=True);atexit._run_exitfuncs();os._exit(3)
    threading.Thread(target=f,daemon=True).start()
limit(600 if os.environ.get('STILLS') else 1320)
import s5_3_luanti as LT
_e='every night you somebody';SNAPS=[x+'.jpg' for x in('every','every night','every night you',_e,_e+' (2)',_e+' different',_e+' different (2)',_e+' different (3)')]
T0=5700/60;T1=5876/60
desktop();clock('03:14',25)
gm=LT.luanti(500,46,1380,900);dump('luanti');alpha(gm,0)
# --- the desktop as s5_2 left it
ex=downloads(40,60,900,560);nt=notes(1470,50,410,470)
pa=paint(180,40,1230,940);wm=winmerge(300,150,1360,800,True)
vc,c=vclock(330,130,1240,820)
ca=budget(150,70,1540,860);front(ca);V=[w['w'] for w in line('v5')['words']]
for i,j in((0,4),(4,8),(8,len(V))):say(' '.join(V[i:j]));time.sleep(.3);j<len(V) and sk(ENTER);time.sleep(.3)
front(vc);say(' '.join(w['w'] for w in line('v6')['words']));time.sleep(.3);click(1354,843);time.sleep(1.5)
pv=viewer(36,128,1010,830);dump('viewer');alpha(pv,0)
[front(h) for h in(ex,nt,pa,wm,ca,vc)];time.sleep(.5)
s=Show(T0,T1);s.add(Mark(),Visualizer(),flockw([(T0,vc),(T0,gm),(96.53,pv)],95.32),Nag())
s.add(LT.Still(gm,94.97));s.post(94.97,97.95,lambda v,p:LT.resume(gm));s.at(T0,lambda:clock('03:22',25)).at(96.53,lambda:clock('03:33',25))
# v7: a match at the barrels, the whole house on "gasoline", down it comes under the photos
s.open(T0,gm,d=.05);s.type('v7');st=[-1]
FT,FV=(95.293,95.5,95.75,95.80,95.95,96.12,96.45,96.6,97.15,97.75,97.93),(.012,.05,.10,.26,.52,.78,1.,1.,1.45,1.94,1.98)
def burn(p):
    q=round(float(np.interp(95.293+p*(97.93-95.293),FT,FV))*40)/40
    if q!=st[0]:st[0]=q;LT.fire(max(.012,q));time.sleep(.3)
s.tween(95.293,97.93,burn)
# v8: the next photo on every word, faster at the end
s.open(96.53,pv,d=.05);W8=[w['t0'] for w in line('v8')['words']]
for t in(W8[1],W8[2],W8[3],97.27,W8[4],97.64,97.79):s.at(t-.01,nx,.4)
s.cursor([(T0,1354,843),(95.25,1300,800),(95.6,1010,690),(96.2,1040,640),(96.5,900,760),(97.2,940,800),(97.94,925,790)])
s.run()
