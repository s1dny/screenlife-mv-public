# choco=irfanview setup=scenes/s7_disk.py
import sys;sys.path[:0]=['.','scenes']
from lib import *
import socket
T0,T1=7409/60,7760/60                                       # 123.483 129.333
PH=open(r'C:\s7\photo.txt').read()
ic=desktop();clock('04:31',25)
open(r'C:\ProgramData\sui\chkdsk.cmd','w').write(f'@"{sys.executable}" "{os.path.abspath("scenes/s7_chkdsk.py")}"\n')
os.makedirs(os.environ['APPDATA']+r'\IrfanView',exist_ok=True)
INI='[WinPosition]\nMaximized=1\n[Viewing]\nFitWindowOption=4\nUseResample=1\nSlowLoading=0\nShowToolbar=1\nBackColor=0\nZoomFactor=1\nZoomOption=0\n[Language]\nDLL=ENGLISH\n'
for d in(os.environ['APPDATA']+r'\IrfanView',r'C:\Program Files\IrfanView'):
    try:open(d+r'\i_view64.ini','w').write(INI)
    except OSError as e:print(e)
IV=r'C:\Program Files\IrfanView\i_view64.exe'
v=socket.socket();v.bind(('127.0.0.1',5788));v.listen(1);K=[]
c=console('cmd /k prompt $P$G & cls','Command Prompt',214,52,1500,846,font=34)
e=explorer('E:\\you',330,250,1240,640,view=1,icon=150)
ph=app([IV,'E:\\you\\'+PH],PH,0,0,1920,1040);time.sleep(1.5);u.ShowWindow(ph,3);time.sleep(1);grab('out/iv.png');alpha(ph,0)
def title():t=C.create_unicode_buffer(300);u.GetWindowTextW(ph,t,300);return t.value
R=open(r'C:\s7\chk.txt','rb').read();P=[0]+[m.start() for m in re.finditer(rb'Progress: 0|Stage 2|Correcting|CHKDSK|Recovering orphaned|Progress|  \d+ unindexed|Phase duration|File ver|Index ver|Windows has|No further|  +\d+ (KB|bytes|total|alloc)',R)]+[len(R)]
P=sorted(set(P));I0=next(i for i,p in enumerate(P) if R[p:p+10]==b'Recovering');I1=max(i for i,p in enumerate(P) if R[p:p+10]==b'Recovering')+1
def out_(a,b):
    if not K:K.append(v.accept()[0])
    K[0].sendall(f'{a} {b}\n'.encode());K[0].recv(1)
class Low(Sheep):
    """while the photo is up, new sheep are only seen for the last bit of their fall, never across the picture"""
    def at(s,i,t):
        q=super().at(i,t)
        return None if q and t>=126.75 and q[1]<760 else q
s=Show(T0,T1);sh=Low();s.add(Mark(),Visualizer(),sh,Nag())
s.open(T0,c,d=.1);[s.at(123.6+x,lambda c=c:ch(c),.012) for c,x in zip('chkdsk e: /f\n',(0,.045,.08,.115,.14,.17,.25,.31,.34,.40,.43,.47,.56))]
q=lambda a,b,i,j:[s.at(a+(b-a)*(k-i)/max(1,j-i),lambda k=k:out_(P[k],P[k+1]),.03) for k in range(i,j)]
q(124.222,124.9,0,I0);q(124.952,126.1,I0,I1);q(126.1,126.28,I1,len(P)-1);s.at(126.3,lambda:(K[0].sendall(b'end\n'),time.sleep(.2),unadmin()),.05)
s.open(126.35,e,d=.08);s.at(126.62,lambda:shell_select(e,PH),.05)
s.open(126.779,ph,d=.03)
n=[0]
def zoom(p):                                                # the viewer's own zoom, 1% a press, every other frame
    w=round(p*52)
    while n[0]<w:key(0x6B);n[0]+=1;settle(ph)
s.tween(126.87,128.606,zoom);s.at(126.9,lambda:print('zoom from',title()));s.at(128.7,lambda:print('zoom to',title()))
s.cursor([(T0,1240,640),(123.95,1300,560),(125.2,1330,590),(126.3,760,560),(126.62,588,446),(126.8,590,450),(127.4,790,560),(128.6,800,552),(129.3,812,560)]);s.click(126.6,588,446,dbl=False)
s.run()
