# setup= choco=   makes assets/s1_3/down: this PC really shuts down, filmed by a SYSTEM program on the winlogon desktop, which then sends the result itself (there is no PC left to do it). Not part of the final render
from s1_3_lib import *
H,N=stage();fr(H)
for c in'goodnight':ch(c);time.sleep(.05)
u.ShowWindow(H,0);alpha(N,1);fr(N);clock('06:09',25);move(400,1010);time.sleep(1);sh('last')
os.environ['T']=os.environ.get('GITHUB_REF_NAME','run/x')[4:];pw=os.path.join(os.path.dirname(sys.executable),'pythonw.exe')
as_system(f'"{pw}" scenes\\s1_3_sys.py {os.environ["T"]}');print(subprocess.run(['sc','create','guard','binPath=',f'cmd.exe /c start "" /b "{pw}" "{os.path.abspath("scenes/s1_3_guard.py")}" {os.environ["T"]} "{os.getcwd()}"'],capture_output=True,text=True));subprocess.run('sc start guard',shell=True,capture_output=True)
L=lambda:''.join(open(f).read() for f in('out/sys.log','out/guard.log') if os.path.exists(f))
for _ in range(90):
    time.sleep(1)
    if L().count('READY')==2:break
print(L(),flush=True)
if L().count('READY')<2:sys.exit('not ready to film')
open('out/go','w').write('1');time.sleep(.5);print(subprocess.run('shutdown /s /f /t 0',shell=True,capture_output=True,text=True),flush=True);time.sleep(300)
