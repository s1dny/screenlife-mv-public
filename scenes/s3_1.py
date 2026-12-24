# choco= setup=
# 46.90-52.60: hundreds of downloads of other people's backs, everything hangs in the gaps, the backup does not fit
from s3_lib import *;from lib import _m,_k
A,B=2814/60,3156/60;T=[beat(x) for x in(47.5,47.86,48.22,49.32,49.69,50.05,50.42,51.15,51.51,51.88,52.24)]
reg(r'Software\Microsoft\Windows\CurrentVersion\Explorer\Advanced','SeparateProcess',1);reg(r'Software\Microsoft\Windows\CurrentVersion\Explorer\OperationStatusManager','EnthusiastMode',1)
TRY(usb,1024);pics(DL,'assets/s3/like/*.jpg','assets/s3/dl/*.jp*')
src=r'C:\Users\sui\Pictures\old phone';os.makedirs(src,exist_ok=True)
for i in range(34):subprocess.run(['fsutil','file','createnew',f'{src}\\VID_2025{(1002,1011,1018,1031,1109,1124,1206,1219,1225)[i//4]}_{17+i%4}{(i*37)%60:02}{(i*23)%60:02}.mp4',str((110+i*37%90)<<20)],capture_output=True)
desktop();clock('00:43',25);U=open('assets/s3/thumbs.txt').read().split()
a=chrome_dl('https://www.flickr.com/groups/1129290@N24/pool/',70,40,1200,860,9331);time.sleep(7);c=cdp_(9331)
print(js(c,"(()=>{const F=r=>{for(const e of r.querySelectorAll('*')){if(/^(reject|deny) non/i.test((e.innerText||'').trim())&&!e.children.length){e.click();return e.innerText}let k=e.shadowRoot;try{k=k||e.contentDocument}catch(_){}if(k){const q=F(k);if(q)return q}}};return F(document)||'no banner'})()"));time.sleep(1);front(a);click(1232,783);time.sleep(.5);js(c,'scrollTo(0,300)');time.sleep(2);G('z1_a')
c('Target.createTarget',url='about:blank',background=True);time.sleep(1);c=cdp_(9331,'about:blank');c('Page.navigate',url='https://en.wikipedia.org/wiki/Hair');time.sleep(3);fetch(c,U[:60],.17);time.sleep(4);old={z[0] for z in wins()};c('Target.createTarget',url='chrome://downloads/',newWindow=True);time.sleep(3)
b=next(z[0] for z in wins() if z[0] not in old and z[1]=='Chrome_WidgetWin_1');place(b,690,130,1120,830);G('z1_b');print('files',len(os.listdir(DL)))
ex=explorer(DL,180,300,1080,660,1,96);print('separate',pid(ex),pid(u.FindWindowW('Shell_TrayWnd',None)))
no=[];NP=((720,400),(840,480),(600,310))
for i in range(3):
    h=TRY(opwin,copyhere(src,'E:\\'))
    if h:time.sleep(1.5);place(h,*NP[i],448,238);time.sleep(.2);alpha(h,0);no.append((h,NP[i]))
place(a,70,40,1200,860);place(b,690,130,1120,830);front(a);front(b)
cp=[];km=max(SONG['kick'])
for i,n in enumerate(('backup','backup 2','usb stuff','phone (all)')):
    d='C:\\Users\\sui\\Documents\\'+n;os.makedirs(d,exist_ok=True);h=opwin(copyhere(src,d))
    if h:place(h,*((760,560),(330,420),(860,300),(600,180))[i],448,287);time.sleep(.3+.2*i);u.ShowWindow(h,0);z=Slow(pid(h),lambda t:0 if 50.55<=t<51.148 else .001+.024*(feat('kick',t)/km)**1.5);z.start();cp.append((h,z))
s=Show(A,B);s.add(Mark(),Visualizer(),Sheep(),Nag(),*[z for _,z in cp])
fetch(c,U[60:66],.17);hangs([b]);G('z1_0')
s.at(T[0],lambda:(back([a]),front(b)),.15)
n=[0]
def more(p):
    n[0]+=1
    if n[0]%3==0 and 66+n[0]//3<len(U):c('Page.navigate',False,url=U[66+n[0]//3]+'?download')
s.tween(T[0]+.02,48.28,more)
s.at(47.6,lambda:_m(0x800,-240),.03);s.at(47.72,lambda:_m(0x800,-240),.03);s.open(T[1],ex);s.at(48.3,lambda:(suspend(pid(ex)),hangs([b]),G('z1_h')))
def shut():
    r=W.RECT();u.GetWindowRect(b,C.byref(r));click(r.right-30,r.top+14);time.sleep(4);G('z1_x')
s.at(48.75,shut)
s.at(T[3]-.017,lambda:(key(27),back([ex,a]),front(b),time.sleep(.5)),.15)
for i,(h,z) in enumerate(cp):s.at(T[3+i]-.002,z.stop,.01);s.open(T[3+i],h);s.at(T[3+i]+.15,z.start,.01)
for i,(h,_) in enumerate(no):s.open(T[7]+i*.05,h)
for t,(h,q) in zip((T[9],T[10]),no[::-1]):s.click(t,q[0]+375,q[1]+165);s.close(t+.12,h,.05)
s.at(52.2,lambda:G('z1_e'))
s.cursor([(A,1240,560),(47.1,1262,548),(47.35,1190,600),(47.7,1010,520),(48.2,900,600),(48.34,905,604),(48.7,1779,146),(48.8,1780,147),(49.05,1180,420),(49.25,1010,520),(49.6,1100,700),(50.4,1000,520),(50.62,1010,526),(51.0,1040,512),(51.3,1060,500)])
if len(no)==3:s.cursor([(51.6,960,520),(T[9]-.05,975,475),(T[9]+.12,976,476),(T[10]-.05,1215,645),(52.4,1214,646),(52.58,1180,640)])
s.run()
