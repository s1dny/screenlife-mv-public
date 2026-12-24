# choco=audacity setup=scenes/s3_3_setup.py
# 56.62-62.85: voicemail 07 from you, in Audacity: played, looked at as a spectrogram, one bit looped slowly, the quiet end amplified; it hangs
from s3_3_lib import *
A,B=3397/60,3771/60;Q=56.5                                                       # the file starts at song time Q: file time = song time - Q
for r_ in(winreg.HKEY_CURRENT_USER,winreg.HKEY_LOCAL_MACHINE):reg(r'Software\Microsoft\Windows\Windows Error Reporting','DontShowUI',0,root=r_);reg(r'Software\Microsoft\Windows\Windows Error Reporting','Disabled',0,root=r_)
desktop();clock('01:12',25);SRC='assets/s3_3/voicemail_07.wav'
D=r'C:\Users\sui\Desktop\phone backup\voicemail';os.makedirs(D,exist_ok=True)
for n,kb,m in(('voicemail_01.wav',412,'2026-01-09 17:21'),('voicemail_02.wav',188,'2026-01-30 12:02'),('voicemail_03.wav',1306,'2026-02-14 19:48'),('voicemail_04.wav',655,'2026-03-03 09:15'),('voicemail_05.wav',240,'2026-04-17 18:37'),('voicemail_06.wav',371,'2026-05-22 08:09'),('voicemail_07.wav',0,'2026-06-11 02:26'),('voicemail_08.wav',902,'2026-09-02 10:40'),('voicemail_09.wav',164,'2026-11-19 14:13')):
    p=D+'\\'+n;shutil.copy(SRC,p) if not kb else open(p,'wb').write(open(SRC,'rb').read(44)+bytes(kb*1024-44));m=datetime.datetime.fromisoformat(m).timestamp();os.utime(p,(m,m))
X,Y,WD,H=70,90,1340,760
ch_=chrome('https://manual.audacityteam.org/man/amplify.html',330,24,1290,900,9332,tabs=['https://manual.audacityteam.org/man/spectrogram_view.html','https://en.wikipedia.org/wiki/Pocket_dialing']+TABS[:5]);time.sleep(5)
ex=explorer(D,1010,150,850,440,4)
T=r'C:\Users\sui\Documents\voicemails.txt';open(T,'w').write('03 mom\n04 pharmacy\n05 you, bus late\n06 you, keys\n07 you, ');nt_=app(['notepad.exe',T],'voicemails',1270,440,560,390);alpha(nt_,0)
a=Aud(D+r'\voicemail_07.wav',X,Y,WD,H);front(a.h);a('FitInWindow:');a('FitV:');time.sleep(.6);a.cal(.4,5,(0,6.5));FIT=a.V;a('SelectTime: Start=0 End=0');time.sleep(.4)
front(nt_);key(0x11,0x23);u.SetWindowPos(ch_,0,0,0,0,0,0x13);u.SetWindowPos(ex,0,0,0,0,0,0x13);alpha(ex,1);alpha(nt_,1);front(nt_);front(a.h);time.sleep(.4);G('s3_a')
px=lambda t:a.px(t-Q);YY=Y+330
s=Show(A,B);s.add(a,Mark(),Visualizer(),Sheep(rects=lambda t:[(X,Y,WD,H)] if t<61.4 else []),Nag())
def play(k=0x20):
    front(a.h);a.ready();key(k);e=time.monotonic()+3
    while a.head() is None and time.monotonic()<e:time.sleep(.01)
    a.track(lambda t:t-Q)
# 1. all of it, turned into a spectrogram on the way
a('SelectTime: Start=.1 End=.1');time.sleep(.3)
s.at(A,play,.02)
MX,MY=X+144,Y+162                                                             # the track's ... menu
def menu():a.off();click(MX,MY);time.sleep(.25);stop(a.p);G('s3_m')
def spec():key(27);a('SetTrackVisuals: Track=0 Display=Multiview');time.sleep(.12);stop(a.p);G('s3_v')
s.at(57.725,spec,.02)
s.cursor([(A,640,520),(56.9,620,500),(57.3,MX+30,MY+14),(57.45,MX+4,MY+2),(57.8,MX+2,MY+3),(58.2,700,430),(58.45,860,470)])
# 2. gap: hung, the playhead stands still
G1=[0]
def h1():
    a.on=None;go(a.p);G1[0]=hangs(a.h);G('s3_h1')
s.at(58.5,h1,.05);s.cursor([(58.6,864,474),(58.75,900,440),(58.9,850,455),(59.1,872,470)])
def b1():go(a.p);time.sleep(1.2);place(a.h,X,Y,WD,H);time.sleep(.3);front(a.h);a('Stop:');time.sleep(.3);a('SelectTime: Start=3.0 End=3.0');time.sleep(.3);G('s3_b1')
s.at(59.183,b1,.1)
# 3. the short bit: select, zoom in, loop, play it slowly
s.at(59.217,lambda:(move(px(59.5),YY),time.sleep(.03),_m(2)),.03);s.cursor([(59.2,FIT[1]+(59.5-Q-FIT[0])*FIT[2],YY),(59.4,FIT[1]+(60.02-Q-FIT[0])*FIT[2],YY+6)]);s.st.append((59.2,59.4));s.at(59.4,lambda:_m(4),.05)
def zoom(t0,t1):a(f'SelectTime: Start={t0-Q} End={t1-Q}');a('ZoomSel:');time.sleep(.4);a.cal(t0-Q+.03,t1-Q-.03,(t0-Q,t1-Q))
def z2():zoom(59.5,60.02);a('SelectTime: Start=3.0 End=3.52');front(a.h);key(ord('L'));time.sleep(.35);G('s3_z')
s.at(59.467,z2,.1);s.at(59.55,play,.02)
def dead():a.off();a('Stop:');time.sleep(.4);G('s3_d')
s.at(59.983,dead,.1);s.cursor([(59.5,760,440),(59.9,790,452),(60.12,800,455)])
# 4. silence: 07 is...
s.at(60.317,lambda:(move(1560,700),front(nt_),time.sleep(.2)),.05);s.cursor([(60.3,1560,700),(60.8,1572,716)]);s.type('butt dial??',60.38,60.82)
# 5. the quiet end, louder
def sel3():
    front(a.h);key(ord('L'));a('FitInWindow:');time.sleep(.4);a.V=FIT;a('SelectTime: Start=4.75 End=5.75');time.sleep(.4)
s.at(61.0,sel3,.1)
DL_=[0]
def dlg():
    old={z[0] for z in wins()};e=time.monotonic()+4;key(0x11,0x10,ord('Y'))
    while time.monotonic()<e and not DL_[0]:
        time.sleep(.05);DL_[0]=next((z[0] for z in wins() if z[0] not in old and z[1]=='#32770'),0)
    time.sleep(.4);print('dialog',DL_,DL_[0] and rect(DL_[0]));G('s3_g')
s.at(61.05,dlg,.05)
def ok():key(13);time.sleep(1);G('s3_l')
s.at(61.33,ok,.1)
def big():
    u.ShowWindow(a.h,3);time.sleep(.6);a.x,a.y,a.w=-1,-8,1921;a('FitV:');zoom(61.3,62.25);G('s3_k')
s.at(61.4,big,.1);s.at(61.433,play,.02)
s.cursor([(61.0,1300,620),(61.3,900,560),(61.5,880,540),(62.2,1790,64)])
# 6. nothing answers any more
def h2():
    a.on=None;go(a.p);G1[0]=hangs(a.h);G('s3_h2')
s.at(62.25,h2,.05)
def shut():
    click(1896,10);time.sleep(6);G('s3_x')
s.at(62.5,shut,.1);s.cursor([(62.46,1897,11),(62.6,1896,12),(62.84,1090,560)])
s.run();print(a.log,flush=True);__import__('atexit')._run_exitfuncs();os._exit(0)
