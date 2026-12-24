"""probe: when does Windows whiten a hung window, and why does its copy vanish for a while"""
import sys;sys.path[:0]=['.','scenes']
from lib import *
import ctypes as C
os.makedirs('out',exist_ok=True);desktop();clock('04:11',25)
u.GhostWindowFromHungWindow.restype=W.HWND;u.GhostWindowFromHungWindow.argtypes=[W.HWND];nt=C.WinDLL('ntdll')
def anim(on):
    a=(W.UINT*2)(8,on);u.SystemParametersInfoW(0x49,8,a,3)
    for s in(0x1003,0x1043,0x103F,0x1013):u.SystemParametersInfoW(s,0,C.c_void_p(on),3)
WP=r'C:\Program Files\Windows NT\Accessories\wordpad.exe'
def mk(x,p=WP,m='WordPad'):
    h=app([p],m,x,120,800,700);front(h);[ch(c) for c in 'better get that paper'];time.sleep(.5);return h
def bright(x):
    a=np.asarray(__import__('PIL.ImageGrab',fromlist=['x']).grab());return a[250:700,x+40:x+700].min(),round(float(a[250:700,x+40:x+700].mean()),1)
def test(n,x,pokes,up=False,p=WP,m='WordPad'):
    h=mk(x,p,m);k=mk(1050,'notepad.exe','Notepad') if up else 0;front(h);q=W.DWORD();u.GetWindowThreadProcessId(h,C.byref(q));P=k32.OpenProcess(0x800,0,q.value)
    for _ in range(4000):u.PostMessageW(h,0x84,0,0)
    nt.NtSuspendProcess(W.HANDLE(P));T=time.monotonic();g0=None;acted=0
    while (e:=time.monotonic()-T)<22:
        g=u.GhostWindowFromHungWindow(h);v=bool(g and u.IsWindowVisible(g))
        if g!=g0 or int(e*2)!=int((e-.3)*2):print(n,round(e,1),'ghost',g,'vis',v,'min/mean',bright(x),'fg',u.GetForegroundWindow()==g,flush=True)
        if g and not g0:g0=g;t0=e
        if not g:click(x+300,132)
        elif acted==0 and e-t0>.5:
            acted=1
            if up:u.SetForegroundWindow(g);u.SetWindowPos(k,W.HWND(-1),0,0,0,0,0x13);u.SetWindowPos(k,W.HWND(-2),0,0,0,0,0x13);print('raised')
            if 'client' in pokes:click(x+300,500)
            if 'key' in pokes:ch('a')
            if 'x' in pokes:click(x+780,132)
        pump();time.sleep(.3)
    grab(f'out/{n}.png');print(n,[(z[1],z[2]) for z in wins() if z[2] and z[1]!='mvlayer'][:8])
    k32.TerminateProcess(W.HANDLE(k32.OpenProcess(1,0,q.value)),0);k and close(k);time.sleep(1.5)
def T(*a,**k):
    try:test(*a,**k)
    except BaseException as e:print('FAIL',a[0],repr(e))
T('a_none',100,'');T('b_client_key',100,'client key');T('c_up',100,'',up=True)
anim(1);time.sleep(.5)
T('d_anim',100,'');T('e_anim_client_key',100,'client key');T('f_anim_note',100,'client',p='notepad.exe',m='Notepad');T('g_anim_x',100,'x')
print([z for z in wins() if z[1]=='#32770'])
