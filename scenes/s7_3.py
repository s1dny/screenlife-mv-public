# choco=obsidian setup=scenes/s7_setup3.py
import sys;sys.path[:0]=['.','scenes']
from s7_lib import *
import s7_graph as Q
T0,T1=7760/60,8111/60                                       # 129.33 135.18
o=notes(side=True);clock('04:44',25);B=Q.B
PH='E:\\you\\'+open(r'C:\s7\photo.txt').read()
hx=glob.glob(r"C:\Program Files*\HxD\HxD*.exe");print(hx)
if hx:
    hx=app([hx[0],PH],'IMG_08',1010,96,850,560);time.sleep(1);alpha(hx,0);print([z for z in wins() if 'HxD' in z[2]])
p=VAULT+r'\someone like you.md';L0=open(p).read();open(p,'w').write('person asleep on the train - no\nnoor (left handed!!) - no\nguy on the 412, same walk - no\ngirl with your bag - its a common bag\nbarista, wednesdays - maybe\n  she said "next"\n\n'+L0)
ph=app(['notepad.exe',p],'someone like you',1120,300,740,500);alpha(ph,0)
r=subprocess.run('findstr /s /i "you" *.md',shell=True,capture_output=True,cwd=VAULT).stdout;open(r'C:\s7\find.txt','wb').write(r);LN=[m.end() for m in re.finditer(rb'\n',r)];print(len(LN),r[:300])
open(r'C:\ProgramData\sui\findstr.cmd','w').write(f'@"{sys.executable}" "{os.path.abspath("scenes/s7_tick.py")}" C:\\s7\\find.txt 5789\n')
F=Feed(5789);c=console('cmd /k prompt $P$G & cls','Command Prompt',900,560,960,440,font=26,cwd=VAULT)
s=Show(T0,T1);last=[0]
def f(t):
    d=Q.dark(t);o(f"S7.theme({str(d).lower()})");P,C=Q.state(t);x,y,z=Q.cam(t);h=Q.HUB if t<B(1) else Q.KEY['slu'] if t<B(2) else Q.HUB if B(7)<=t<B(8) else 'null'
    o(f"S7.p[0].r.fLineSizeMult={3 if B(7)<=t<B(8) else 1 if t<B(3) else .5}")
    o(f"S7.put(0,'{pack(P,C)}',{z},{x},{y},{h},{Q.fade(t)});S7.paint()")
f(T0)
s.at(T0,lambda:front(o.h));s.at(B(4)-.001,lambda:(o("app.workspace.leftSplit.collapse()"),time.sleep(.6),o("S7.p[0].r.onResize()")),.1)
s.add(Each(T0,T1,f),Sheep(),Nag())
if hx:s.open(B(8),hx);s.close(B(12),hx,d=.05)
s.open(B(9),ph);s.open(B(10),c);s.type('findstr /s /i "you" *.md\n',B(10)+.05,B(11)-.05);s.close(B(12),ph,d=.05);s.close(B(12),c,d=.05)
ed=[0]
def roll(t):
    '''the mouse wheel over the hex view'''
    if not hx:return
    if not ed[0]:u.WindowFromPoint.argtypes=[W.POINT];u.WindowFromPoint.restype=W.HWND;ed[0]=u.WindowFromPoint(W.POINT(1180,300))
    if int(t*60)%4==0:u.PostMessageW(ed[0],0x20a,(-120&0xffff)<<16,300<<16|1180)
s.add(Each(B(8)+.2,B(9),roll),Each(B(11),B(12),roll))
def g_(t):
    n=int((t-B(11)+.03)*330)
    if n>0:F.out(LN[min(len(LN)-1,n)])
s.add(Each(B(11)-.03,B(12),g_))
s.cursor([(T0,1140,585),(B(1),1125,572),(B(2),1000,600),(B(4),1080,560),(B(5.5),1210,700),(B(6.8),996,590),(B(7.9),1000,596),(B(8.8),1330,300),(B(9.8),1480,470),(B(10.6),1240,700),(B(11.9),1330,820),(B(13.5),1420,640),(T1,1385,600)])
s.run()
