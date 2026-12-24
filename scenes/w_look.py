import sys;sys.path.insert(0,'.')
from lib import *
threading.Thread(target=lambda:(time.sleep(150),print('WATCHDOG'),os._exit(3)),daemon=True).start()
ic=desktop();clock('02:41',25);os.makedirs('out',exist_ok=True)
def shot(n,cmd=None,w=2.5,m=None):
    if cmd:subprocess.Popen(cmd,shell=True)
    time.sleep(w);hide_runner();unadmin();grab(f'out/s{n}.png')
shot("00");[print(z) for z in wins()]
if '-' not in sys.argv:
    shot('01',r'start "" winver')
    shot('02','start "" taskmgr',5)
    shot('03',r'explorer.exe C:\Users\sui',3)
    shot('04','explorer.exe shell:MyComputerFolder',3)
    shot('05','start cmd /k "whoami & hostname & ver & echo %USERPROFILE% & dir C:\\ & systeminfo | findstr /b /c:OS /c:Host /c:Reg"',9)
    subprocess.run('taskkill /f /im winver.exe',shell=True)
    shot('06','start ms-settings:about',6)
    key(0x5b);shot('07',None,3);key(0x1b)
print(subprocess.run('whoami & hostname & set USER',shell=True,capture_output=True,text=True).stdout);print('\n'.join(f'{c} | {t} | {r}' for _,c,t,r in wins()))
