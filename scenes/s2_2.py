# choco=vlc libreoffice-fresh
import sys;sys.path.insert(0,'scenes')
from s2_2_lib import *
from lib import _m,_k
T0,T1=2148/60,2814/60
subprocess.run([sys.executable,'-m','pip','install','-q','opencv-python-headless'])
os.makedirs('out',exist_ok=True);desktop();gate();A='assets/s2_2/';ST=r'C:\Users\sui\.t';YOU=r'C:\Users\sui\Pictures\you';D=r'C:\Users\sui\Documents'
for d in(PF,ST,YOU):os.makedirs(d,exist_ok=True)
def stamp(p,h,m,s=0):q=time.mktime((2026,12,25,h,m,s,0,0,-1));os.utime(p,(q,q))
# the folder: what was saved so far, and what is saved while we watch (kept aside, moved in on the beat)
LATE=['DSC02041.jpg','bus.jpg','download (34).jpg','DSC04410.jpg','download (18).jpg','IMG_2288.jpg','coat hook.jpg','IMG_2067.jpg','download (36).jpg','DSCN1504.jpg','download (38).jpg','download (37).jpg']
MOPS=['mop-head.jpg','download (22).jpg','download (3).jpg','0815071432.jpg','6930954954_9f1c2e07ab_b.jpg','original.jpg','download (23).jpg','soju.jpg','DSCN2214.jpg','s-l1600.jpg','helmet.jpg','wigs.jpg']
PIC=sorted(glob.glob(A+'pics/*.jpg'));old=[p for p in PIC if os.path.basename(p) not in LATE];random.Random(4).shuffle(old)
for i,p in enumerate(old):q=PF+'\\'+os.path.basename(p);shutil.copy(p,q);stamp(q,0,i*19//len(old),i%60)
for i,n in enumerate(LATE):shutil.copy(A+'pics/'+n,ST);stamp(ST+'\\'+n,0,20+i//5,i*5)
for i,n in enumerate(MOPS):shutil.copy(A+'new/'+n,ST);stamp(ST+'\\'+n,0,36+i//6,i*5)
shutil.copy(A+'IMG_0432.jpg',YOU);F=lambda n:PF+'\\'+n
P=DESK+r'\find_you.py';open(P,'w').write(CODE)
# windows
G,g_=web(gurl('back of head brown hair reddit'),100,24,1330,990,9420,1.5,'g');BAR=(560,118)
def sorry(q):
    if '/sorry/' in(g_.js('g','location.href') or'/sorry/'):print('captcha, duckduckgo instead',flush=True);g_.go('g',ddg(q),4,DISMISS)
def images(q):print('images',g_.js('g',TAB('Images')),flush=True);time.sleep(5);sorry(q);g_.js('g',DISMISS)
sorry('back of head brown hair reddit');images('back of head brown hair reddit')
EX=explorer(PF,880,250,990,730,1,150);newest(EX);EX2=explorer(PF,60,150,1240,820,1,190);newest(EX2)
CA=ods(130,50,1560,900);alpha(CA,0)
VS=vscode(P,250,56,1440,940);alpha(VS,0)
PV={n:viewer(p,*r) for n,p,r in(('coat',ST+'\\download (37).jpg',(1130,60,620,860)),('you',YOU+'\\IMG_0432.jpg',(330,190,820,700)),('scare',ST+'\\original.jpg',(60,60,560,740)),('mop',ST+'\\mop-head.jpg',(1300,300,560,700)),('snow',F('2392562229_2225421d16_z.jpg'),(1330,470,500,550)),('hat',ST+'\\soju.jpg',(40,430,480,590)),('end',ST+'\\DSCN2214.jpg',(1360,40,540,480)))}
open(D+r'\differences.txt','w').write('differences\n\ntaller\nleft handed\ndoesnt hum\n');NO=notepad(D+r'\differences.txt',70,580,500,420,26)
W_={}
for i,(n,x,a) in enumerate((('ever',gurl('is it normal to see someone everywhere'),(80,40,1180,800)),('scarecrow','https://www.wikihow.com/Make-a-Scarecrow',(620,180,1180,800)),('yt','https://www.youtube.com/results?search_query=how+to+forget+someone',(120,190,1180,800)),('quiz','https://www.gotoquiz.com/are_you_over_your_ex_6',(780,90,1060,760)),('world','https://www.worldometers.info/world-population/',(330,120,1240,820)))):
    H,T=web(x,*a,9430+i,1.5,'w',js='' if n=='quiz' else DISMISS);alpha(H,0);W_[n]=(H,T);print(n,T.js('w','document.title+" | "+location.href'),flush=True)
PA=app(['mspaint.exe',F('4632737108_853211bbe2_z.jpg')],'MSPaintApp',300,110,1060,820);front(PA);time.sleep(.8);click(1130,180);time.sleep(.4)
cir=lambda p:(747+50*math.cos(-1.2+p*7.2)*(1+.12*p),507+56*math.sin(-1.2+p*7.2)*(1-.08*p))       # sui drew round the one in the field
move(*cir(0));_m(2)
for i in range(61):move(*cir(i/60));time.sleep(.012)
_m(4);move(1000,1000);time.sleep(.5);grab('out/paint.png');alpha(PA,0)
V=Vlc(1180,130,640,720,hold=lambda t:t);alpha(V.h,0)
for n,(H,T) in W_.items():n=='quiz' or T.js('w',DISMISS)
g_.js('g',DISMISS);W_['ever'][1].js('w','scrollTo(0,0)');clock('00:21',25)
s=Show(T0,T1);s.add(Mark(),Visualizer(),Sheep(),Nag(),V)
s.at(B(41),lambda:clock('00:29',25)).at(B(53.9),lambda:clock('00:37',25))
def now(t,h):
    s.op.append(h);s.at(t,lambda:(E.tab(h,True),alpha(h,1),u.SetWindowPos(h,0,0,0,0,0,0x43),front(h)))
def fall(t,n,h):s.at(t,lambda:(os.replace(ST+'\\'+n,PF+'\\'+n),refresh(h),time.sleep(.8)),.05)
# 32: looking for heads, then coats; every find lands in the folder
now(T0,EX);now(T0+.001,G);s.at(T0+.002,lambda:(alpha(EX,1),u.SetWindowPos(EX,0,0,0,0,0,0x53)))
for i,n in enumerate(LATE):fall(B(32.5 if i<6 else 35)+(i%6 if i>5 else i)*.5*.36538*(1 if i<6 else .8),n,EX)
bx,by=BAR
s.cursor([(35.8,980,560),(B(32.7),760,430),(B(33),bx+4,by+3)]);s.click(B(33.1),bx,by);s.at(B(33.15),lambda:key(0x11,ord('A')))
s.type('coat that looks like a person',B(33.2),B(34.8))
def enter():
    key(13);e=time.monotonic()+15
    while time.monotonic()<e and 'coat' not in(g_.js('g','location.href') or''):time.sleep(.3)
    time.sleep(3);sorry('coat that looks like a person');g_.js('g',DISMISS);u.SetWindowPos(EX,0,0,0,0,0,0x53)
s.at(B(35)-.01,enter);s.at(B(36)-.01,lambda:(images('coat that looks like a person'),u.SetWindowPos(EX,0,0,0,0,0,0x53)));s.cursor([(B(35),bx+60,by+40),(B(35.8),470,392),(B(36.6),1010,520)])
# 37: the list
s.open(B(37),CA,d=.09);s.at(B(37)+.01,lambda:(key(0x11,0x24),[key(0x28) for _ in ROWS],time.sleep(.5)))
s.type('24 dec\tgoogle images\tback of a head\tears\tno\n',B(37.4),B(40.6));s.cursor([(B(37.5),900,640),(B(39),1040,560),(B(40.8),860,500)])
# 41: the script
s.open(B(41),VS,d=.09);s.at(B(41)+.01,lambda:(front(VS),key(0x11,0x31),key(0x11,0x23),time.sleep(.4)))
s.type('print("best:", *max(best))',B(41.3),B(43));s.at(B(43.2),lambda:(key(0x11,ord('S')),time.sleep(.6)));s.at(B(43.4),lambda:(key(0x11,0xC0),time.sleep(.5)))
s.type('python find_you.py',B(43.6),B(44.9));s.at(B(45)-.02,lambda:(key(13),time.sleep(5)))
N=len(PIC)
for k in range(6):s.at(B(45.5+k*.5),tick,.08)
fr=[B(48.5)+i/60 for i in range(int((B(50)-B(48.5))*60)-1)];q=N-6
for i,t in enumerate(fr):s.at(t,lambda n=q*(i+1)//len(fr)-q*i//len(fr):[tick() for _ in range(n)],.05)
s.at(B(50),lambda:(time.sleep(2),tick(),time.sleep(1)),.3);s.cursor([(B(43),1180,600),(B(45),1040,700),(B(48),1250,640),(B(50),700,930),(B(50.8),940,880)])
# 51: the winner, next to you
s.open(B(51),PV['coat'],d=.09);s.open(B(52),PV['you'],d=.09);s.cursor([(B(51.4),1400,520),(B(52.2),1420,480),(B(53),760,520)])
s.open(B(53.5),NO,d=.09);s.at(B(53.5)+.01,lambda:key(0x11,0x23));s.type('made of wood',B(53.8),B(55.2))
s.at(B(54.9),lambda:W_['ever'][1].js('w','scrollTo(0,0)'))
# 55: one more on every beat, twice as fast in the last bar
R=[(55.5,W_['ever'][0]),(56.5,PV['scare']),(57,W_['scarecrow'][0]),(58,EX2),(59,W_['yt'][0]),(59.5,PV['mop']),(60,PA),(60.5,W_['quiz'][0]),(60.75,V.h),(61,W_['world'][0]),(61.25,PV['snow']),(61.5,PV['hat']),(62,PV['end'])]
s.at(B(55),lambda:(refresh(EX2),time.sleep(1)))
for b,h in R:s.open(B(b),h,d=.07)
for i,n in enumerate(MOPS[:8]):fall(B(58.1)+i*.0457*2,n,EX2) if n not in('mop-head.jpg','original.jpg') else None
s.cursor([(B(54.5),980,700),(B(55.8),760,420),(B(57.4),1180,560),(B(58.6),700,520),(B(59.8),1240,400),(B(61),900,620),(B(62.4),1010,560)])
s.run()
