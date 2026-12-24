"""Real Audacity 3.7, driven through its own scripting pipe. Nothing in here can block a run: every call has a time limit and, once Audacity is lost, returns None at once.
    from aud_lib import Audacity
    a=Audacity(x,y,w,h,'C:\\\\...\\\\voicemail_07.wav')      # wav or .aup3; first line of the script: # choco=audacity
    a.track('name',height=330) a.zoom(0,2.5) a.px(1.2) a.select(1,1.4) a.cursor(1.2) a.label('work',.08,.22) a.edit_label(0,'word') a.view('Spectrogram') a.quit()
    s.add(a); a.follow(lambda t:(t0,t1) or t0 or None)      # selection / edit cursor set for every video frame, no playback
    a('AnyCommand: X=1') -> answer text, or None            # https://manual.audacityteam.org/man/scripting_reference.html
    a.ok says whether it still answers. a.h window, a.shown=(t0,t1) seconds on screen."""
import sys;sys.path[:0]=[p for p in('.','scenes') if p not in sys.path]
from lib import *
import glob,threading
k32=C.WinDLL('kernel32',use_last_error=True)                                    # own copy: remembers the error of the last call
for f_,a_,r_ in((k32.CreateFileW,[C.c_wchar_p,W.DWORD,W.DWORD,C.c_void_p,W.DWORD,W.DWORD,W.HANDLE],W.HANDLE),(k32.CreateEventW,[C.c_void_p,W.BOOL,W.BOOL,C.c_wchar_p],W.HANDLE),(k32.WriteFile,[W.HANDLE,C.c_void_p,W.DWORD,C.c_void_p,C.c_void_p],W.BOOL),(k32.ReadFile,[W.HANDLE,C.c_void_p,W.DWORD,C.c_void_p,C.c_void_p],W.BOOL),
 (k32.WaitForSingleObject,[W.HANDLE,W.DWORD],W.DWORD),(k32.GetOverlappedResult,[W.HANDLE,C.c_void_p,C.c_void_p,W.BOOL],W.BOOL),(k32.CancelIo,[W.HANDLE],W.BOOL),(k32.ResetEvent,[W.HANDLE],W.BOOL),(k32.CloseHandle,[W.HANDLE],W.BOOL)):f_.argtypes=a_;f_.restype=r_
class _OV(C.Structure):_fields_=[('a',C.c_void_p),('b',C.c_void_p),('o',W.DWORD),('oh',W.DWORD),('ev',W.HANDLE)]
class _Pipe:
    """one end of a named pipe, every read and write with a time limit"""
    def __init__(s,name,end):
        while 1:
            s.h=k32.CreateFileW('\\\\.\\pipe\\'+name,0xC0000000,0,None,3,0x40000000,None)
            if s.h and s.h!=C.c_void_p(-1).value:break
            if time.monotonic()>end:raise TimeoutError('pipe '+name)
            time.sleep(.1)
        s.ev=k32.CreateEventW(None,True,False,None)
    def io(s,fn,buf,n,ms):
        o=_OV();o.ev=s.ev;k32.ResetEvent(s.ev);d=W.DWORD();s.keep=(o,buf)
        if not fn(s.h,buf,n,None,C.byref(o)) and C.get_last_error()!=997:return None    # not even started (the other end is gone): there is nothing to wait for
        if k32.WaitForSingleObject(s.ev,max(0,int(ms))):k32.CancelIo(s.h);k32.WaitForSingleObject(s.ev,500);return None
        return d.value if k32.GetOverlappedResult(s.h,C.byref(o),C.byref(d),False) else None
    def write(s,b,ms):return s.io(k32.WriteFile,C.create_string_buffer(b,len(b)),len(b),ms)
    def read(s,ms):b=C.create_string_buffer(4096);n=s.io(k32.ReadFile,b,4096,ms);return b.raw[:n] if n else None
def _pid(h):p=W.DWORD();u.GetWindowThreadProcessId(W.HWND(h),C.byref(p));return p.value
def _isolate(e):return e.replace('\\','\\\\')
class Audacity:
    LEFT,RIGHT=188,23                                                         # px from the window's left edge to the first sample, and from the last one to the right edge
    def __init__(s,x,y,w,h,file=None,theme='light',label=28,limit=100,hidden=False,keys=None):
        """starts Audacity with no first-run, update or welcome window and opens file. limit = seconds for all of it. keys={'Amplify':'Ctrl+Shift+Y'} adds shortcuts"""
        T=time.monotonic();s.end=T+limit;s.ok=False;s.h=0;s.shown=None;s.fn=None;s.last=None;s.n=0;s.t_cmd=[];s.box=(x,y,w,h);s.labels=0;s.file=file;s.log=[]
        try:s._start(theme,label,keys or{})
        except Exception as e:print('AUDACITY did not start:',repr(e),flush=True);s._report('start');return
        print(f'AUDACITY ready in {time.monotonic()-T:.1f}s, window {s.h}',flush=True)
        if hidden:alpha(s.h,0)
    def _start(s,theme,label,keys):
        subprocess.run('taskkill /f /im Audacity.exe',shell=True,capture_output=True,timeout=20);d=os.path.expandvars(r'%APPDATA%\audacity')
        shutil.rmtree(os.path.expandvars(r'%LOCALAPPDATA%\Audacity\SessionData'),ignore_errors=True);os.makedirs(d,exist_ok=True)      # no 'recover project' question
        exe=glob.glob(r'C:\Program Files*\Audacity\Audacity.exe')[0];m=os.path.dirname(exe)+r'\modules\mod-script-pipe.dll'
        info=subprocess.run(['powershell','-NoProfile','-c',f"$v=(Get-Item '{exe}').VersionInfo;\"$($v.FileMajorPart) $($v.FileMinorPart) $($v.FileBuildPart)\";(Get-Item '{m}').LastWriteTime.ToString('yyyy-MM-ddTHH:mm:ss')"],capture_output=True,text=True,timeout=30).stdout.split();v=info[:3];print('Audacity','.'.join(v),info[3:],flush=True)
        # without all three version numbers Audacity takes the file for an older one, forgets the answers below and shows its three start windows, which is what hung every run
        cfg={'':{'NewPrefsInitialized':1,'SendAnonymousUsageInfo':0},'Version':dict(zip(('Major','Minor','Micro'),v)),'Update':{'UpdateNoticeShown':1,'DefaultUpdatesChecking':0},'GUI':{'ShowSplashScreen':0,'Theme':theme,'LabelFontSize':label,'LabelFontFacename':'Segoe UI','ShowClipping':0},'Locale':{'Language':'en'},'Module':{'mod-script-pipe':1},'ModulePath':{'mod-script-pipe':_isolate(m)},'ModuleDateTime':{'mod-script-pipe':info[3]},'Warnings':{'CopyOrEditUncompressedDataFirstAsk':1},'NewKeys':keys}
        open(d+r'\audacity.cfg','w').write(''.join((f'[{g_}]\n' if g_ else'')+''.join(f'{a}={b}\n' for a,b in q.items()) for g_,q in cfg.items() if q))
        s.p=subprocess.Popen([exe]+([s.file] if s.file else[]))
        while not(s._main() and 'ToSrvPipe' in s._pipes()):
            if time.monotonic()>s.end:raise TimeoutError('window or pipe')
            if s.p.poll() is not None:raise RuntimeError(f'Audacity ended: {s.p.returncode}')
            s.dialogs();time.sleep(.25)
        s.h=s._main();s.o=_Pipe('ToSrvPipe',s.end);s.i=_Pipe('FromSrvPipe',s.end);s.ok=True;s.place(*s.box);want=os.path.splitext(os.path.basename(s.file))[0] if s.file else''
        while s.ok and time.monotonic()<s.end:                                   # the file is imported after the start
            r=s('GetInfo: Type=Tracks',10)
            if not s.file or(r and '"name"' in r):break
            time.sleep(.3)
        time.sleep(.5);s.dialogs();s.place(*s.box);s.h=s._main() or s.h
        if not s.ok:raise TimeoutError('no answer')
    def _pipes(s):
        try:return os.listdir('\\\\.\\pipe\\')
        except OSError:return[]
    def _mine(s):return[z for z in wins() if _pid(z[0])==s.p.pid]
    def _main(s):return max(((z[3][2]*z[3][3],z[0]) for z in s._mine() if z[1].startswith('wxWindow') and z[3][2]>500 and z[3][3]>300),default=(0,0))[1]
    def dialogs(s):
        """closes any message window of Audacity's own; returns their titles. The plug-in scan of a first start is left alone: closing it ends Audacity"""
        o=[]
        for z in s._mine():
            if z[1]=='#32770' and 'plugin' not in z[2].lower() and 'plug-in' not in z[2].lower():print('AUDACITY dialog closed:',z[2],flush=True);o.append(z[2]);close(z[0])
        return o
    def _report(s,why):
        os.makedirs('out',exist_ok=True)
        try:grab(f'out/FAIL_audacity_{re.sub("[^A-Za-z0-9]+","_",why)[:30]}.png');print('AUDACITY windows:',s._mine() if hasattr(s,'p') else'',flush=True)
        except Exception as e:print(e)
    def __call__(s,c,wait=5):
        """one scripting command; the answer, or None. After two missed answers (dialogs are closed in between) Audacity counts as lost"""
        if not s.ok:return None
        T=time.monotonic();b=c.encode()+b'\r\n\0';r=b''
        if s.o.write(b,wait*1000) is None:s.ok=False;print('AUDACITY does not take',c,flush=True);s._report(c);return None
        for turn in(0,1):
            e=time.monotonic()+wait
            while time.monotonic()<e:
                if s.p.poll() is not None:s.ok=False;print('AUDACITY has ended, at',c,flush=True);return None
                q=s.i.read((e-time.monotonic())*1000)
                if q:r+=q.replace(b'\0',b'')
                if b'finished:' in r and r.endswith(b'\n\n'):
                    s.t_cmd.append(time.monotonic()-T);r=r.decode('utf8','replace').strip()
                    if 'Failed' in r or 'Syntax' in r:print('AUDACITY',c,'->',r[-200:],flush=True)
                    return r
            if not s.dialogs():print('AUDACITY slow:',c,flush=True)
        s.ok=False;print('AUDACITY lost at',c,repr(r[-200:]),flush=True);s._report(c);return None
    def place(s,x,y,w,h):s.box=(x,y,w,h);u.ShowWindowAsync(W.HWND(s.h),1);u.SetWindowPos(W.HWND(s.h),0,x-7,y,w+14,h+7,0x4040);time.sleep(.3)
    def track(s,name=None,height=None,i=0):
        if name:s(f'SetTrackStatus: Track={i} Name="{name}"')
        if height:s(f'SetTrackVisuals: Track={i} Height={height}')
    def view(s,kind='Spectrogram',i=0):
        """'Waveform', 'Spectrogram' or 'Multiview'"""
        r=s(f'SetTrackVisuals: Track={i} Display={kind}',8);time.sleep(.3);return r
    def zoom(s,a,b):
        """a..b seconds fill the window. Leaves the edit cursor at a. Measures where times are on screen (window must be visible; else a close guess)"""
        s(f'SelectTime: Start={a} End={b}');s('ZoomSel:');s.shown=(a,b);s.cursor(a);x,y,w,h=s.box;s.map=(a,x+s.LEFT,(w-s.LEFT-s.RIGHT)/(b-a))
        try:
            time.sleep(.6);R=lambda:np.asarray(__import__('PIL.ImageGrab',fromlist=['x']).grab((x+150,y+100,x+w-20,y+h-140)).convert('RGB')).astype(int)
            z=R();s.select(a+(b-a)*.25,a+(b-a)*.75);time.sleep(.6);q=R();m=(abs(q-z).sum(2)>9).mean(0);c=np.nonzero(m>.25)[0]
            if len(c)>40:
                x0,x1=x+150+c[0],x+150+c[-1]+1;k=(x1-x0)/((b-a)*.5);g0=s.map;guess=g0[1]+(b-a)*.25*g0[2]
                if abs(x0-guess)<60 and abs(k/g0[2]-1)<.1:s.map=(a+(b-a)*.25,x0,k);print('AUDACITY zoom',a,b,'measured',x0,x1,flush=True)
                else:print('AUDACITY zoom',a,b,'measured',x0,x1,'expected',round(guess),flush=True)
            else:print('AUDACITY zoom',a,b,'not measured',flush=True)
        except Exception as e:print('AUDACITY zoom',repr(e))
        s.cursor(a)
    def fit(s):s('FitInWindow:');s('FitV:')
    def px(s,t):"""screen x of file time t""";a,x,k=s.map;return x+(t-a)*k
    def select(s,a,b,wait=5):
        q=(round(a,4),round(b,4))
        if q!=s.last:s(f'SelectTime: Start={q[0]} End={q[1]}',wait);s.last=q
    def cursor(s,t,wait=5):s.select(t,t,wait)
    def label(s,text,a,b=None):
        """a finished label over a..b (the selection stays where it was)"""
        k=s.last;b=a if b is None else b;s.select(a,b);s('AddLabel:');s(f'SetLabel: Label={s.labels} Text="{text}" Start={a} End={b} Selected=0');s.labels+=1
        if s.labels==1:s('SetTrackVisuals: Track=1 Height=130')                  # room for a second row: a word wider than its label pushes the next one down
        s.last=None;k and s.select(*k)
    def edit_label(s,i,text):s(f'SetLabel: Label={i} Text="{text}"')
    def follow(s,fn):"""from now on, every frame: fn(t) -> file time, (from,to), or None to leave it""";s.fn=fn
    def draw(s,t):
        if s.fn and s.ok:
            q=s.fn(t)
            if q is not None:s.select(*(q if isinstance(q,(tuple,list)) else(q,q)),wait=2)
    def quit(s):
        s.ok=False
        for q in('i','o'):hasattr(s,q) and k32.CloseHandle(getattr(s,q).h)
        subprocess.run(['taskkill','/f','/pid',str(s.p.pid)],capture_output=True,timeout=20) if hasattr(s,'p') else 0
    def speed(s):t=sorted(s.t_cmd);return f'{len(t)} commands, median {t[len(t)//2]*1000:.0f} ms, slowest {t[-1]*1000:.0f} ms' if t else'no commands'
