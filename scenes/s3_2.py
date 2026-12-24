# choco= setup=
# 52.60-56.62: dupeGuru, picture mode: is anybody in Downloads the same picture as you
from s3_lib import *;from lib import _m,_k
A,B=3156/60,3397/60;K=[beat(x) for x in(52.97,53.34,53.71,54.07,54.44,54.8,55.17,55.53,55.9,56.26)]
me=PIC+r'\you';pics(me,'assets/s3/you/*.jpg');pics(DL,'assets/s3/dl/*.jp*','assets/s3/like/*.jpg')
reg(r'Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced','SeparateProcess',1)
desktop();clock('00:58',25);X,Y,WD,H=70,40,1330,800
dg=dupeguru([me,DL],X,Y,WD,H,20,[me]);G('z2_a')
ex=explorer(me,1130,70,740,520,1,128)
place(dg,X,Y,WD,H);alpha(ex,1);front(dg);z=Slow(pid(dg),lambda t:.3)
s=Show(A,B);s.add(Mark(),Visualizer(),Sheep(),Nag(),z);D=[0]
def press(x,y,x1=None):
    move(x,y);time.sleep(.05);_m(2);time.sleep(.05)
    if x1:
        for i in range(9):move(x+(x1-x)*i/8,y);time.sleep(.02)
    _m(4);time.sleep(.15)
s.at(52.79,lambda:(press(X+WD-40,Y+H-18),z.start()),.1)
def done():
    """the scan gets all the time it needs, off camera; then the columns are widened once"""
    z.stop();time.sleep(14);old={q[0] for q in wins()};front(dg);G('z2_c')
    press(X+240,Y+111,X+520);press(X+700,Y+111,X+660);key(0x11,ord('I'));time.sleep(1)
    n=[q for q in wins() if q[0] not in old and 'Qt' in q[1]];print('details',n)
    if n:D[0]=n[0][0];place(D[0],1000,250,880,700);time.sleep(.5);alpha(D[0],0)
    front(dg);press(X+300,Y+144+99);time.sleep(.6);G('z2_d')
s.at(K[1],done,.2)
s.at(K[2],lambda:(D[0] and u.SetWindowPos(D[0],0,0,0,0,0,0x13)),.1);s.tween(K[2],K[2]+.13,lambda p:D[0] and alpha(D[0],.12+.88*out(p)))
RY=lambda i:Y+144+i*33                                                      # sui clicks down the list, then goes back to the one that has you in it
for i,t in zip((8,10,12,14,18,1),K[3:9]):s.click(t,X+300,RY(i));s.cursor([(t-.06,X+300,RY(i)),(t+.1,X+301,RY(i)+1)])
s.click(K[9],X+11,RY(1)+1);s.at(56.55,lambda:G('z2_e'))
s.cursor([(A,1190,700),(52.77,X+WD-46,Y+H-16),(52.95,X+WD-52,Y+H-22),(53.3,700,420),(53.6,X+300,RY(3)),(53.8,X+301,RY(3)+2),(56.23,X+11,RY(1)+1),(56.6,X+13,RY(1)+3)])
s.run()
