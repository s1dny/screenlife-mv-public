# choco=audacity
import sys;sys.path[:0]=['.','scenes']
from lib import *
from aud_lib import Audacity
import threading
threading.Timer(400,lambda:(print('TEST TIME OUT',flush=True),os._exit(3))).start()
desktop();clock('03:33',25);os.makedirs('out',exist_ok=True);G=lambda n:(time.sleep(.4),grab(f'out/p_{n}.png'))
f=DESK+'\\vocal 24 dec.wav';shutil.copy('assets/s6/vocal.wav',f)
a=Audacity(130,90,1640,830,f);G('1start');a.track(height=330);a.zoom(0,2.5);G('2zoom')
a.label('work',.08,.22);a.label('hard',.26,.4);G('3labels');a.select(.5,.9);G('4select');a.zoom(1,2);move(a.px(1.5),500);G('5zoom2');a.cursor(1.5);G('6cursor')
a.view('Spectrogram');G('7spec');a.view('Multiview');G('8multi');a.view('Waveform');a.zoom(0,2.5);a.cursor(0);print(a.speed(),flush=True);n=len(a.t_cmd)
W_=[('might',.4,.6),('kill',.64,.8),('myself',.8,1.31)];s=Show(101,102.4);s.add(Mark(),a,Visualizer(),Sheep(),Nag());a.follow(lambda t:(0,t-101))
for w,b,e in W_:s.at(101+b,lambda w=w,b=b,e=e:a.label(w,b,e),.03)
s.cursor([(101,900,700),(102.4,1200,620)]);s.run();print(a.speed(),len(a.t_cmd)-n,flush=True);G('9end')
# a file that does not exist, and a killed Audacity: nothing may hang
a.p.kill();T=time.monotonic();print('killed ->',a('SelectTime: Start=0 End=1'),a.ok,f'{time.monotonic()-T:.1f}s',flush=True);b=Audacity(300,200,1200,700,DESK+'\\nothing.wav',limit=40);G('10missing');print('missing',b.ok,flush=True);b.quit()
v=r'C:\Users\sui\Desktop\voicemail_07.wav';shutil.copy('assets/s3_3/voicemail_07.wav',v);c=Audacity(70,90,1340,760,v,theme='light',keys={'Amplify':'Ctrl+Shift+Y'});c.fit();G('11voicemail');c.view('Spectrogram');G('12vmspec');print(c.ok,c.speed(),flush=True);c.quit();print('ALL DONE',flush=True);os._exit(0)
