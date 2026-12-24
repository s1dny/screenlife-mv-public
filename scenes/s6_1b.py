# choco=audacity
"""100.83-105.22, v11: labelling the vocal in Audacity, over v9's Chrome and v10's console"""
from s6_1b_lib import *
from aud_lib import Audacity
_t=threading.Timer(1200,lambda:(print('TIME OUT',flush=True),grab('out/p_timeout.png'),os._exit(3)));_t.daemon=True;_t.start()
ic=desktop();clock('03:36',25);F0=97.9
# word edges read off the stem's waveform, song seconds
CUT=[('work',101.08,101.22),('hard',101.26,101.40),('might',101.40,101.60),('kill',101.64,101.80),('myself',101.80,102.31),('exist',102.52,102.89),('through',102.90,103.05),('audio',103.06,103.41),('but',103.63,103.76),('all',103.77,103.89),('my',103.90,104.00),('problems',104.02,104.29),('as',104.30,104.50),('real',104.52,104.69),('as',104.72,104.79),('hell',104.80,105.22)]
VIEW=[(100.8333,100.95,102.40),(102.44,102.44,103.50),(103.55,103.56,105.30)]      # from when, what the window shows
def goo2():goo(1)
def cmd():
    """as s6_1 left it"""
    h=H['cmd']=console('cmd /k prompt $P$G & cls','Command Prompt',770,120,1140,480,font=32);front(h)
    for c in('find you','where you',"fucked up","can't feel myself"):tkey(c+'\n');time.sleep(1.2)
def aud():
    d=DOC+'song\\';os.makedirs(d,exist_ok=True)
    for f,g_ in(('vocal','vocal take 3'),('beat','beat')):shutil.copy(f'assets/s6_1b/{f}.wav',d+g_+'.wav')
    a=K['aud']=Audacity(130,90,1640,850,d+'vocal take 3.wav')
    if not a.h:return
    H['aud']=a.h;a('SetPreference: Name="/GUI/ShowClipping" Value=1 Reload=1');a.track('vocal take 3',330);a.label('feel',100.16-F0,100.31-F0);shot('aud1')
    a(f'Import2: Filename="{d}beat.wav"',20);a.track('beat',150,2);a('SelectTracks: Track=0 TrackCount=1 Mode=Set');a(FOC);a.zoom(*(x-F0 for x in VIEW[0][1:]));print(a('GetInfo: Type=Tracks'),a.speed());shot('aud2')
FOC='SetTrackStatus: Track=0 Focused=1 Selected=1'
prep(goo2,cmd,aud);clock('03:36',25);A=K['aud']
s=S(6050/60,6313/60);s.add(Mark(),Visualizer(),Sheep(rects=tops((0,999,70,50,1330,850),(0,999,770,120,1140,480),(100.85,999,130,90,1640,850))),Nag())
s.there('goo','cmd');s.up(6050/60,'aud',d=.05)
def look(i):
    A.last=None;i==1 and A.view('Spectrogram');i==2 and A.view('Waveform');A.zoom(*(x-F0 for x in VIEW[i][1:]));A('SelectTracks: Track=0 TrackCount=1 Mode=Set');A(FOC)
for i in(1,2):s.at(VIEW[i][0],lambda i=i:look(i),.25)
def sel(t):
    """the selection runs along with the voice, a word at a time"""
    x=next((x for x in CUT if x[1]<=t<x[2]),None);return(x[1]-F0,t+1/60-F0) if x else t-F0 if t>=100.95 else None
A.follow(sel);s.add(A)
for c,a,b in CUT:s.at(a,lambda c=c,a=a,b=b:A.label(c,a-F0,b-F0),.05)
def loud(a,b,r):A('SelectTracks: Track=0 TrackCount=1 Mode=Set');A(FOC);A.select(a-F0,b-F0);A(f'Amplify: Ratio={r} AllowClipping=1',15);A.last=None
s.at(104.53,lambda:loud(104.52,104.70,5),.15);s.at(104.81,lambda:loud(104.80,105.22,9),.15);s.at(105.04,lambda:loud(103.56,105.30,6),.15)
def X(t):
    v=[v for v in VIEW if v[0]<=t][-1] if t>=VIEW[0][0] else VIEW[0];return 318+(t-v[1])/(v[2]-v[1])*1429
s.cursor([(100.833,1000,560),(101.0,560,430)]+[(q,min(1750,X(q)+26),440+(i%3)*11) for i,q in enumerate((101.1,101.3,101.6,101.8,102.3,102.42,102.56,102.8,103.05,103.4,103.53,103.66,103.9,104.1,104.4,104.65,104.8,105.0,105.2))])
print('show at',round(time.monotonic()-T0));s.run();print(A.speed(),A.ok,flush=True);A.quit()
