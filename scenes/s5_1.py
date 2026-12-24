# choco=winmerge
# 83.00-90.97: v1 Google Translate, v2 python reversed string, v3 typed in Paint, v4 two diary weeks in WinMerge
from s5_lib import *;from lib import _m,_k
T1=5458/60
desktop();clock('02:35',25)
ex=downloads(40,60,900,560);nt=notes(1572,64,330,440)
tr=chrome('https://translate.google.com/?sl=en&tl=ja&op=translate',150,112,1400,800,port=9455,extra=['--force-device-scale-factor=1.5']);time.sleep(4);c=cdp(9455);c.js("document.querySelector('textarea').focus()");dump('translate')
pa=paint(180,40,1230,940);time.sleep(1);front(pa)
key(0x12);time.sleep(.3);key(ord('H'));time.sleep(.4);say('t');time.sleep(.6)
move(250,215);time.sleep(.1);_m(2);[(move(250+k*88,215+k*8),time.sleep(.03)) for k in range(11)];_m(4);time.sleep(.8);dump('paint')
wm=winmerge(300,150,1360,800);dump('winmerge')
for h,k,t,_ in wins():
    if k=='#32770' and t=='WinMerge':sk(ENTER);time.sleep(.5)
front(wm);click(1150,620);time.sleep(.3);sk(CTRL,END);time.sleep(.4);sk(0x74);time.sleep(1.5)
same=next((z[0] for z in wins() if z[1]=='#32770' and z[2]=='WinMerge'),None);dump('same');same and(alpha(same,0),u.SetWindowPos(same,None,790,470,0,0,0x15))
Y=r'C:\Users\sui\py';os.makedirs(Y,exist_ok=True)
open(Y+r'\typer.py','w').write(r'''import time
def slow(s):
    for i,c in enumerate(s):
        while int(open('n.txt').read() or 0)<=i:time.sleep(.004)
        print(c,end='',flush=True)
    print()
''')
def N(i):
    for _ in range(20):
        try:open(Y+r'\n.txt','w').write(str(i));return
        except OSError:time.sleep(.003)
N(0)
os.environ.update(PYTHON_BASIC_REPL='1',NO_COLOR='1')
py=console('python -q','python',330,520,1240,400,font=36,cwd=Y);front(py);time.sleep(1.5);say('"sui"[::-1]\n');time.sleep(.3);say('from typer import slow\n');time.sleep(.6);dump('python')
for h in(tr,pa,wm,py):alpha(h,0)
front(ex);front(nt);time.sleep(.5)
s=Show(83,T1);s.add(Mark(),Visualizer(),flockw([(83,tr),(84.66,py),(86.54,pa),(87.88,wm)]),Nag())
for a,b in((84.7,'02:41'),(86.44,'02:48'),(87.88,'02:57')):s.at(a,lambda b=b:clock(b,25))
fl=lambda t,d=.3:s.at(t,lambda:None,d)
s.open(83,tr);s.type('v1');[fl(t,.4) for t in(83.7,83.95,84.2,84.5)]
s.open(84.66,py);s.type('slow("taht ekil uoy fi kcab eht morf ti tih"[::-1])',84.7,85.44);s.at(85.5,lambda:ch('\n'),.1)
k=0
for i,w in enumerate(line('v2')['words']):
    x=(' ' if i else'')+w['w'];d=(w['t1']-w['t0'])*.7/len(x) if i<8 else .05/len(x)      # 'that' stands before Paint covers it
    for j,_ in enumerate(x):k+=1;s.at(w['t0']-.02+j*d,lambda k=k:N(k),.03)
s.open(86.54,pa);s.type('v3')
gx,gy=820,56;AX=[0,60,-45,62,-58,70,-66,60,-30,0];AT=[86.81,86.9,87.0,87.1,87.21,87.32,87.43,87.55,87.66,87.78]
s.cursor([(83,980,700),(83.6,1010,745),(84.5,1080,690),(84.66,1180,650),(85.45,1240,850),(86.2,1010,500),(86.55,gx+20,gy-6),(86.7,gx,gy)]+[(t,gx+a,gy+abs(a)/14) for t,a in zip(AT,AX)])
def grip(p):q=s.pos(86.81+p*.97);u.SetWindowPos(pa,None,int(180-7+q[0]-gx),int(40+q[1]-gy),0,0,0x15)
s.tween(86.81,87.78,grip)
s.open(87.88,wm)
if same:s.at(87.95,lambda:(alpha(same,1),front(same)),.05);s.at(88.19,lambda:sk(ENTER),.3)
s.at(88.22,lambda:front(wm),.05)
V=line('v4')['words'];words(s,V,0,3);s.at(89.0,lambda:(sk(ENTER),time.sleep(.1),sk(0x74),time.sleep(.5),sk(CTRL,END)),.4);words(s,V,3,9);s.at(90.68,lambda:sk(0x74),.6)
[fl(t) for t in(88.7,89.0,89.7,90.1,90.6)]
s.cursor([(87.95,1000,560),(88.17,985,634),(88.5,1180,700),(89.05,1320,760),(89.9,1290,720),(90.3,700,640),(90.6,560,585),(90.97,900,600)])
s.run()
