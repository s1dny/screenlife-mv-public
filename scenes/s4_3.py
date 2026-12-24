# (81.85-83.0) the beat slams back: every drawing of you that sui made tonight, one Paint window after another
import sys;sys.path.insert(0,'scenes')
from s4_lib import *
import s4_draw as D
A,B=4911/60,4980/60
ic=desktop();ic.move('you.png',*DROP)
W0=[(81.85,'you.png',700,60,1120,800,'best'),(82.02,'you2.png',30,330,980,690,'profile'),(82.205,'asdf.png',1290,250,980,700,'hairy'),(82.385,'Untitled.png',110,20,900,600,'stick'),(82.57,'back.png',830,320,1010,690,'back'),
 (82.66,'eyes.png',40,190,1000,720,'close'),(82.752,'us.png',620,130,1060,720,'two'),(82.843,'you3.png',330,250,1100,740,'crossed'),(82.935,'sheep.png',500,110,1140,780,'sheep')]
s=Show(A,B);O=[]
for t,n,x,y,w,h,f in W0:
    a,X,Y=paint(n,x,y,w,h);draw_now(X,Y,getattr(D,f)(),min(1,(h-260)/540));alpha(a,0);O.append(a);s.open(t,a,d=.05)
clock('02:33',25)
s.add(Mark(),Visualizer(),Sheep(mode=hush),Nag())
s.cursor([(A,1318,626),(82.0,1100,520),(82.3,1260,300),(82.6,1120,620),(82.8,900,420),(82.99,1010,380)]);s.run()
