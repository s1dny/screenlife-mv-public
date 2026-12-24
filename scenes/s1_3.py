# setup= choco=
"""163.683 - 178.3: dawn, the folder, goodnight, the credits, shut down"""
from s1_3_lib import *
from lib import _m
H,N=stage()
EB=(470,130,1130,770);E=explorer(FOLD,*EB,view=1,icon=196);time.sleep(3);sh('prep_x');alpha(E,0)
B=lambda n:BEATS[n]
OFF,BL=B(480),B(484)-.085                                                      # Shut down is clicked; the screen goes black
PM=lambda:front(u.FindWindowW('Progman',None))
Sheep.F={'zz':[f for f in(3,107,108,107,108,107,31,32,33) for _ in(0,1)]+([0]*10+[1]*10)*8}              # lies down once and sleeps on
s=Show(T0,T1);s.add(Mark(DAWN),Sheep(lambda t:1,mode=lambda t,i:None if t<164.1 else 'zz'),Nag())
hidecur(s,lambda t:t>=OFF)
# the folder: one look through it, then gone for good
FI=(372,44)
s.cursor([(163.6,1180,560),(164.45,1180,560),(165.02,470,96),(165.22,FI[0]+7,FI[1]+5),(165.36,*FI),(165.6,*FI),(166.05,1130,470),(166.9,1150,498),(167.3,1170,520),(167.55,1580,152),(167.66,1577,146),(167.78,1577,146),(168.2,392,62),(168.3,*FI)])
s.at(B(453),lambda:click(*FI),.12);opn(s,B(453)+.05,E,EB)
for t in(166.24,166.36,166.62,166.74,166.97):s.at(t,lambda:wheel(-1),.3)
s.close(B(459),E)
s.at(168.32,lambda:(PM(),click(*FI)),.15)
D={}
def ask():
    PM();key(0x10,0x2e);time.sleep(1.5)
    for h,c,t,r in wins():
        if c=='#32770':D['r']=r;print('DLG',t,r)
    x,y,w,h=D['r'];Y=(x+w-161,y+h-26);N_=(x+w-60,y+h-26);D['Y']=Y
    s.cur=[k for k in s.cur if not 168.4<k[0]<169.3]+[(168.47,*FI),(168.72,N_[0]+4,N_[1]-3),(168.86,N_[0]-2,N_[1]+1),(169.02,Y[0]+4,Y[1]+2),(169.24,*Y)];s.cur.sort(key=lambda k:k[0])
s.at(B(461),ask,.1)
def yes():
    click(*D['Y'])
    for _ in range(60):
        time.sleep(.1)
        if not os.path.exists(FOLD):break
    time.sleep(1);print('GONE',not os.path.exists(FOLD))
s.at(B(463),yes,.2)
# goodnight
TB=(416,1060)
s.cursor([(169.49,TB[0]+3,TB[1]-4),(169.60,*TB),(170.02,900,850),(170.5,1190,838),(171.95,1196,842),(172.30,1534,896),(172.42,1530,891),(172.82,1530,893),(173.10,1562,72),(173.17,1566,65),(173.24,1566,65),(173.50,CI[0]+5,CI[1]+30),(173.56,CI[0],CI[1]+24),(173.75,CI[0],CI[1]+24)])
opn(s,B(464),H,CB);s.op.remove(H)                                              # it has been running all night: its taskbar button is there
s.at(B(464)+.02,lambda:click(1180,891),.1)                                      # focus in the message box, as he left it; the drawn cursor is still on its way
for t,c in zip((169.74,169.88,170.01,170.17,170.98,171.15,171.31,171.50,171.70),'goodnight'):s.at(t,lambda c=c:ch(c),.03)
s.close(B(474),H)
s.at(B(475)+.02,lambda:(PM(),click(CI[0],CI[1]+24)),.1);opn(s,B(475)+.07,N,NB)
# start, right click, shut down
s.cursor([(174.05,1010,640),(174.2,1000,648),(174.55,30,1052),(174.62,22,1060),(174.70,24,1058)])
I,SD=(118,1003),(352,965)                                                     # "Shut down or sign out" > "Shut down"
def menu():
    move(22,1060);_m(8);_m(16);time.sleep(1.2)
s.at(B(478),menu,.1)
def sub():
    move(*I);time.sleep(1.5);grab('out/sub.png');print('SUB',[w[1:] for w in wins()][:8],flush=True)
s.cursor([(174.90,I[0]+4,I[1]-3),(174.97,*I),(175.10,300,1001),(175.24,SD[0]-2,SD[1]+3),(175.32,*SD),(175.6,*SD)]);s.at(174.95,sub,.1)
s.at(171.93,lambda:clock('06:06',25))
s.post(OFF,BL,Film('down',[(OFF,0),(BL,BL-OFF)]).at(OFF,BL));s.post(BL,T1,black)
s.run()
