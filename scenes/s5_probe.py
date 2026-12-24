# choco=winmerge
import sys;sys.path.insert(0,'.')
from lib import *
import urllib.request,glob
os.makedirs('out',exist_ok=True)
def sh(n):grab(f'out/{n}.png');print(n,[w for w in wins() if w[3][2]>50])
def T(n,f):
    try:f()
    except BaseException as e:print(n,'FAIL',repr(e))
desktop();clock('02:35',25)
class CDP:
    def __init__(s,port):
        import websocket
        x=[x for x in json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json')) if x['type']=='page'][0];s.w=websocket.create_connection(x['webSocketDebuggerUrl'],timeout=60)
    def js(s,e):s.w.send(json.dumps(dict(id=1,method='Runtime.evaluate',params=dict(expression=e,returnByValue=True,awaitPromise=True))));return json.loads(s.w.recv())['result'].get('result',{}).get('value')
def tr():
    h=chrome('https://translate.google.com/?sl=en&tl=ja&op=translate',200,60,1400,820,port=9455,extra=['--force-device-scale-factor=1.5']);time.sleep(4);c=CDP(9455);print(c.js("document.title+location.href+[...document.querySelectorAll('button')].map(b=>b.innerText).slice(0,40).join('|')"))
    c.js("document.querySelector('textarea').focus()");sh('tr0');[ch(x) for x in 'i love it when you get a little nasty'];time.sleep(.3);sh('tr1');time.sleep(2);sh('tr2');close(h)
def vc(url,n):
    h=chrome(url,200,60,1400,820,port=9456,extra=['--force-device-scale-factor=1.5']);time.sleep(5);c=CDP(9456);print(c.js("document.title+location.href+'\\n'+document.body.innerText.slice(0,600)+[...document.querySelectorAll('button,input,select')].map(b=>b.outerHTML.slice(0,150)).slice(0,40).join('\\n')"));sh(n)
    if 'vclock' in url:
        print(c.js("(document.querySelector('#btn-set-alarm')||[...document.querySelectorAll('button')].find(b=>/set alarm/i.test(b.innerText))).click();1"));time.sleep(1.5);sh(n+'1')
    close(h);subprocess.run('taskkill /f /im chrome.exe',shell=True,capture_output=True)
def g():
    h=chrome('https://www.google.com/',200,60,1400,820,port=9457,extra=['--force-device-scale-factor=1.5']);time.sleep(4);[ch(x) for x in 'wake me up from'];time.sleep(1.5);sh('g');close(h)
def paint():
    k=r'Software\Microsoft\Windows\CurrentVersion\Applets\Paint\Text'
    reg(k,'TypeFaceName','Arial',1);reg(k,'PointSize',36);reg(k,'Bold',0);reg(k,'ShowTextTool',1)
    im=Image.new('RGB',(1000,760),'white');im.paste(Image.open('assets/s5/corgi.jpg').convert('RGB').resize((1000,665)),(0,95));p=r'C:\Users\sui\Pictures\5496434649.png';im.save(p)
    h=app(['mspaint.exe',p],'5496434649',250,60,1240,860);time.sleep(2);sh('pa0');click(300,240);
    for q in glob.glob('x'):pass
    key(0x12,ord('H'));time.sleep(.5);sh('pa1');key(ord('T'));time.sleep(.5);click(290,260);time.sleep(.5);[ch(x) for x in 'wiggle them ass cheeks'];time.sleep(.5);sh('pa2')
    subprocess.run(['reg','query',r'HKCU\Software\Microsoft\Windows\CurrentVersion\Applets\Paint','/s'])
def pv():
    P=r'C:\Users\sui\Pictures\halloween';shutil.copytree('assets/s5/party',P);F=sorted(os.listdir(P));print(F)
    subprocess.Popen(f'rundll32 "C:\\Program Files\\Windows Photo Viewer\\PhotoViewer.dll", ImageView_Fullscreen {P}\\{F[0]}');time.sleep(5);sh('pv0')
    h=win('Photo Viewer',10);place(h,300,80,1100,820);time.sleep(1);sh('pv1');front(h)
    for i in range(3):
        key(0x27);a=time.monotonic();time.sleep(.12);sh(f'pv{i+2}')
def wm():
    exe=next(p for p in(r'C:\Program Files\WinMerge\WinMergeU.exe',os.path.expandvars(r'%LOCALAPPDATA%\Programs\WinMerge\WinMergeU.exe')) if os.path.exists(p));print(exe)
T('tr',tr);T('vc',lambda:vc('https://vclock.com/','vc'));T('oc',lambda:vc('https://onlineclock.net/','oc'));T('g',g);T('paint',paint);T('pv',pv);T('wm',wm)
