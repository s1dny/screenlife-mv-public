"""runs as SYSTEM on the input desktop: films the real lock screen / sign-in screen in real time. argv: out.mkv seconds script ("t:keys;t:keys")"""
import sys,os;sys.path.insert(0,'.')
if __name__=='__main__':sys.stdout=sys.stderr=open(sys.argv[1]+'.log','w',buffering=1);print('up',os.getcwd())
import ctypes as C,ctypes.wintypes as W,time,subprocess,numpy as np,threading
import lib
from lib import u,g,DIB,Dup,_k,ch
u.OpenInputDesktop.restype=W.HANDLE;u.OpenInputDesktop.argtypes=[W.DWORD,W.BOOL,W.DWORD];u.SetThreadDesktop.argtypes=[W.HANDLE];u.CloseDesktop.argtypes=[W.HANDLE]
def dname(h):b=C.create_unicode_buffer(99);n=W.DWORD();u.GetUserObjectInformationW(W.HANDLE(h),2,b,198,C.byref(n));return b.value
def attach():
    h=u.OpenInputDesktop(0,0,0x10000000)
    return (h,dname(h)) if h and u.SetThreadDesktop(h) else (h,f'attach failed {C.get_last_error()}')
def keys_(q):
    attach()
    for T,k in q:
        while time.monotonic()-T0<T:time.sleep(.002)
        attach();print('key',round(time.monotonic()-T0,2),k,flush=True)
        if k=='LOCK':pass
        elif k.startswith('vk'):v=int(k[2:]);_k(v,u.MapVirtualKeyW(v,0),0);time.sleep(.03);_k(v,u.MapVirtualKeyW(v,0),2)
        else:ch(k)
if __name__=='__main__':
    out,sec,scr=sys.argv[1],float(sys.argv[2]),sys.argv[3];print('go')
    q=[(float(a.split(':',1)[0]),a.split(':',1)[1]) for a in scr.split(';') if a]
    print(attach());ff=subprocess.Popen([r'C:\ff\ffmpeg.exe','-v','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','60','-i','-','-c:v','libx264rgb','-preset','ultrafast','-crf','2','-g','60',out],stdin=-1)
    T0=time.monotonic();threading.Thread(target=keys_,args=(q,),daemon=True).start()
    a=np.zeros((1080,1920,4),np.uint8);n=0;dup=None;new=0;d=None;last='';lt=0
    while (t:=time.monotonic()-T0)<sec:
        if t-lt>.1:
            lt=t;h,nm=attach()
            if nm!=last:print(round(t,2),'desktop',nm);last=nm;dup=None;Dup.one=None
        try:
            if dup is None:dup=Dup.get(True)
            new+=bool(dup.read(a))
        except Exception as e:
            print(round(t,2),'dup',e);dup=None;Dup.one=None
            try:
                d=d or DIB(1920,1080);dc=u.GetDC(None);g.BitBlt(d.dc,0,0,1920,1080,dc,0,0,0x40CC0020);g.GdiFlush();u.ReleaseDC(None,W.HDC(dc));a[:]=d.a
            except Exception as e:print(e)
        want=int((time.monotonic()-T0)*60)
        while n<=want:ff.stdin.write(a);n+=1
        time.sleep(max(0,n/60-(time.monotonic()-T0)))
    ff.stdin.close();ff.wait();print('frames',n,'new',new)
