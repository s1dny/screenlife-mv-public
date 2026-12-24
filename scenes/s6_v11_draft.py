# choco=audacity
"""97.93-105.22: v9 Google, v10 a console, v11 Audacity"""
from s6_lib import *
from aud_lib import Audacity
ic=desktop();clock('03:33',25)
# word edges read off the stem's waveform, song seconds
CUT=[('work',101.08,101.22),('hard',101.26,101.40),('might',101.40,101.60),('kill',101.64,101.80),('myself',101.80,102.31),('exist',102.52,102.89),('through',102.90,103.05),('audio',103.06,103.41),('but',103.63,103.76),('all',103.77,103.89),('my',103.90,104.00),('problems',104.02,104.29),('as',104.30,104.50),('real',104.52,104.69),('as',104.72,104.79),('hell',104.80,105.22)]
def aud():
    f=DESK+'\\vocal 24 dec.wav';shutil.copy('assets/s6/vocal.wav',f);a=K['aud']=Audacity(130,90,1640,830,f)
    if a.h:H['aud']=a.h
    a.track('vocal 24 dec',340);a.zoom(2.42,4.4);K['m2']=getattr(a,'map',(2.42,318,732));a.zoom(0,2.45);K['m1']=getattr(a,'map',(0,318,592));print(K['m1'],K['m2']);shot('aud')
def cmd():con(770,120,1140,480)
prep(goo,cmd,aud);clock('03:33',25)
s=S(5876/60,6313/60);s.add(Mark(),Visualizer(),Sheep(rects=tops((0,999,70,50,1330,850),(99.46,999,770,120,1140,480),(100.93,999,130,90,1640,830))),Nag())
s.there('goo');s.at(97.8,lambda:(front(H['goo']),K['goo'].js(FOCUS),time.sleep(.3)));s.type('v9')
s.at(99.285,lambda:(key(0x11,0x32),time.sleep(.5)),.2)
s.up(99.46,'cmd',d=.1);w=WD(10);s.words(w[:2],enter=99.975);s.words(w[2:],enter=100.80)
s.up(100.93,'aud',d=.1)
# the edit cursor runs along the voice and marks each word as it is sung; its label drops in under it
A=K['aud'];T2=103.5
def sel(t):
    x=next((x for x in CUT if x[1]<=t<x[2]),None);return (x[1]-101,t-101) if x else max(0,t-101) if t>=100.95 else None
A.follow(sel);s.add(A)
for c,a,b in CUT:s.at(a,lambda c=c,a=a,b=b:A.label(c,a-101,b-101),.05)
s.at(T2,lambda:(A(f'SelectTime: Start=2.42 End=4.4'),A('ZoomSel:'),setattr(A,'last',None)),.1)
def X(t):a,x,k=K['m1' if t<T2 else 'm2'];return x+(t-101-a)*k
s.at(100.9,lambda:clock('03:36',25))
s.cursor([(97.93,1010,600),(98.5,1150,640),(99.0,1168,655),(99.24,500,110),(99.3,452,92),(99.7,700,620),(100.2,640,700),(100.8,1000,600)]+[(q,min(1735,X(q)+34),470+(i%3)*9) for i,q in enumerate((101.1,101.7,102.3,102.6,103.0,103.45,103.62,104.0,104.5,105.0,105.2))])
print('show at',round(time.monotonic()-T0));s.run()
