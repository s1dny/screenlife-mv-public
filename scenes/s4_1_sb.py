"""Dr. Sbaitso in DOSBox: start, talk, read what is on its screen"""
from lib import *
import zipfile,glob
k32.OpenProcess.restype=W.HANDLE;k32.VirtualQueryEx.argtypes=[W.HANDLE,C.c_void_p,C.c_void_p,C.c_size_t];k32.VirtualQueryEx.restype=C.c_size_t
class MBI(C.Structure):_fields_=[('base',C.c_void_p),('ab',C.c_void_p),('ap',W.DWORD),('pi',W.WORD),('size',C.c_size_t),('state',W.DWORD),('prot',W.DWORD),('type',W.DWORD)]
class Doctor:
    def __init__(s,x,y,d=r'C:\Users\sui\Games\SBAITSO',size='1280x800'):
        os.makedirs(d,exist_ok=True);z=zipfile.ZipFile('assets/s4_1/SBAITSO.zip')
        for i in z.infolist():
            if not i.is_dir():open(d+'\\'+os.path.basename(i.filename),'wb').write(z.read(i))
        open(d+'\\s.conf','w').write(f'[sdl]\noutput=ddraw\nwindowresolution={size}\nautolock=false\n[render]\naspect=false\nscaler=normal2x\n[mixer]\nnosound=true\n[cpu]\ncycles=20000\n[autoexec]\nmount c "{d}"\nc:\nSBAITSO2\n')
        s.h=app([(glob.glob(r'C:\Program Files*\DOSBox*\DOSBox.exe')+['?'])[0],'-noconsole','-conf',d+'\\s.conf'],'DOSBox',cwd=d);u.SetWindowPos(s.h,None,x,y,0,0,0x15);time.sleep(6);front(s.h)
        p=W.DWORD();u.GetWindowThreadProcessId(s.h,C.byref(p));s.p=k32.OpenProcess(0x1F0FFF,False,p.value);s.at=None
    def screen(s):
        """the 25 lines of its text screen, read from the emulated video memory"""
        def rd(a,n):b=C.create_string_buffer(n);g_=C.c_size_t();k32.ReadProcessMemory(s.p,C.c_void_p(a),b,n,C.byref(g_));return b.raw[:g_.value]
        if s.at is None:
            a=0;m=MBI();best=[]
            while k32.VirtualQueryEx(s.p,C.c_void_p(a),C.byref(m),C.sizeof(m)):
                if m.state==0x1000 and m.prot&0xff==4:
                    b=rd(m.base,m.size)
                    for q in re.finditer(rb'v.e.r.s.i.o.n. .2.\..2.0.',b,re.S):best.append((m.base or 0)+q.start())
                a=(m.base or 0)+m.size
            s.all=best;print('video memory',[hex(x) for x in best])
            if not best:return[]
            s.at=best[0]-160-2*64                                          # 'version' is on line 2; the exact column does not matter, lines are 160 bytes apart
        b=rd(s.at,4000)[::2].decode('cp437');return[b[i*80:i*80+80] for i in range(25)]
    def say(s,t,wait=1.3,d=.045):
        for c in t+'\n':ch(c);time.sleep(d)
        time.sleep(wait);x=''.join(s.screen()).split('>');return ' '.join(x[-2].split()) if len(x)>1 else ''
