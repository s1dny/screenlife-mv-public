# choco=vlc
"""10.6 - 24.117: the old chat, someone like, the photos, the search box"""
from s1_lib import *
from lib import _m,_k
import s1_hs
T0,T1=636/60,1447/60;B=lambda n:BEATS[n]
P=r'C:\Users\sui\Pictures\you';os.makedirs(P,exist_ok=True);F=sorted(f for f in glob.glob('assets/you/*') if f.lower().endswith(('.jpg','.jpeg')))
for i,f in enumerate(F):
    q=P+'\\'+os.path.basename(f);shutil.copy(f,q);ts=datetime.datetime(2025,11,2).timestamp()+i*225*86400/max(1,len(F));os.utime(q,(ts,ts))
element_install();desk();clock('23:41');reg(r'Control Panel\Accessibility','MessageDuration',20)
K=backup(1316,58,580,360);sh('prep_k')
M=Vlc(1404,474,500,300,1);sh('prep_m');alpha(M.h,0)
G,gjs=google((330,12,1250,1018),1.75,TABS);sh('prep_g');alpha(G,0)
CB=(52,34,1456,906);H,js=element(CB,1.85);fr(H);move(500,600);time.sleep(.3)
for _ in range(3):wheel(3);time.sleep(.2)
SC="[...document.querySelectorAll('.mx_ScrollPanel')].sort((a,b)=>b.clientHeight-a.clientHeight)[0]"
IMG="[...document.images].filter(i=>i.clientWidth>90).sort((a,b)=>b.clientWidth-a.clientWidth)[0]"
S1=js(f"{SC}.scrollTop") or 0
for _ in range(40):
    if js(f"(()=>{{const i={IMG};return i&&i.naturalWidth>9?1:0}})()"):break
    js(f"{SC}.scrollTop-=220");time.sleep(.3)
js(f"{IMG}.scrollIntoView({{block:'center'}})");time.sleep(1);S0=js(f"{SC}.scrollTop") or 0
r=js(f"(()=>{{const b={IMG}.getBoundingClientRect();return [b.x+b.width/2,b.y+b.height/2]}})()");PX,PY=at_css(H,r[0],r[1],1.85);print('scroll',S0,S1,js(f'{SC}.className'),'photo',PX,PY);sh('prep_photo')
js(f"{SC}.scrollTop={S1}");time.sleep(.5);r=js("(()=>{const b=document.querySelector('[contenteditable=true]').getBoundingClientRect();return [b.x,b.y+b.height/2]})()");IX,IY=at_css(H,r[0],r[1],1.85);IX+=90
js("document.activeElement.blur()");sh('prep_e');alpha(H,0)
EB=(1010,330,870,660);E=explorer(P,*EB,view=1,icon=196);time.sleep(2);sh('prep_x');alpha(E,0)
V=photoviewer(P+'\\'+next((os.path.basename(f) for f in F if 'IMG_0432' in f),os.path.basename(F[len(F)//3])));VB=(300,36,860,700);place(V,*VB);time.sleep(1);sh('prep_v');alpha(V,0)
s=Show(T0,T1);s.add(Mark(),M,Visualizer(),Sheep(),Nag())
slip(s,B(34),M.h);slip(s,B(37)+.02,K)
s.at(10.617,lambda:click(115,942),.1);opn(s,B(30)-.18,H,CB)
sc=lambda a,b,A,Z:s.tween(a,b,lambda p:js(f"{SC}.scrollTop={A+(Z-A)*ease(p)}"))
# back through the old messages, the photo of the fridge, down again
sc(10.96,11.45,S1,S0)
s.cursor([(10.6,115,942),(10.72,117,944),(11.1,1010,560),(11.45,PX+30,PY+22),(11.6,PX+4,PY-6),(12.02,PX+16,PY+4),(12.2,PX+20,PY+40),(12.7,IX+30,IY-60),(12.88,IX+4,IY+5),(13.0,IX,IY)])
s.click(11.66,PX+4,PY-6);s.at(B(33)+.06,lambda:(key(27),time.sleep(.3)),.1)
sc(12.24,12.72,S0,S1);s.click(12.92,IX,IY)
say=lambda t,*a:s.at(t,lambda:s1_hs.push(*a),.35)
say(12.42,'kitchen rota','anja','who has the big scissors')
say(B(38)+.02,'mom','mom','are you still up')
say(B(41),'kitchen rota','dave (flat 6)','not me')
say(B(42)+.02,'Marek','Marek','did you water it')
say(B(46),'mom','mom','i can see youre online')
say(B(49),'pc building / hw help','Kuba','anyone else awake lol')
say(B(53),'mom','mom','ok goodnight love')
say(B(57),'Marek','Marek','sui')
def wipe(t0,n=12,dt=.0085):
    for j in range(n):s.at(t0+j*dt,lambda:key(8),.012)
for c in('c1','c2','c3','c4','c5'):s.type(c)
wipe(13.80);s.at(14.54,lambda:key(0x11,8),.03).at(14.59,lambda:key(0x11,8),.03)
s.at(15.27,lambda:key(0x11,0x41),.04).at(15.33,lambda:key(8),.03)
wipe(16.00);s.at(16.74,lambda:key(0x11,8),.03).at(16.80,lambda:key(0x11,8),.03)
s.type('c6')
SX,SY=1450,IY                                                                  # Send, and not
s.cursor([(16.9,IX+8,IY+2),(17.75,SX+4,SY-4),(18.1,SX-1,SY+2),(18.4,1300,740),(18.8,1190,560)])
opn(s,B(50),E,EB);opn(s,B(51),V,VB)
nxt=lambda t,w=.3:s.at(t,lambda:key(0x27),w)
nxt(B(52));nxt(B(53));nxt(B(53)+.18)
s.cursor([(19.4,1180,540),(19.72,1130,470)])
opn(s,B(54),G);s.type('c7')
# the riser: down the suggestions, through the tabs, through the photos, faster and faster
GX=760
s.cursor([(20.4,1110,560),(20.62,GX+60,770),(20.82,GX+50,850),(21.0,GX+62,930),(21.3,700,40),(21.9,940,38),(22.28,960,500),(23.1,900,540),(23.36,GX+230,690),(24.1,GX+236,692)])
for t,k in((B(58),2),(B(58)+.18,3),(B(59),4),(B(59)+.18,5),(B(60),1)):s.at(t,lambda k=k:key(0x11,0x30+k),.3)
opn(s,B(61),V,(380,20,1130,980),d=.05)
for t in(22.40,22.52,22.65,22.75,22.84,22.92,22.99,23.05,23.11,23.16,23.21):nxt(t,.22)
opn(s,23.26,G,(330,12,1250,1018),d=.05)
s.at(23.33,lambda:key(0x11,0x41),.05)
s.type('someone',23.365,23.68).type(' like',23.70,23.93).type(' you',23.96,24.085)
clock('23:41')
for t,m in((13.1,'23:44'),(B(50),'23:47'),(B(54),'23:51'),(B(61),'23:54'),(23.27,'23:55')):s.at(t,lambda m=m:clock(m))
s.run()
