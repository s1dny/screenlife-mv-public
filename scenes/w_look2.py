import sys;sys.path.insert(0,'.')
from lib import *
ic=desktop();clock('02:41',25);os.makedirs('out',exist_ok=True);print('whoami',subprocess.run('whoami&set LOCAL',shell=True,capture_output=True,text=True).stdout)
def shot(n,w=2):time.sleep(w);hide_runner();unadmin();grab(f'out/s{n}.png')
shot('00',3)
for i,p in enumerate((r'C:\Users\sui\Pictures',r'C:\Users\sui','shell:MyComputerFolder')):
    old={z[0] for z in wins()};r=subprocess.run(['explorer.exe',p],capture_output=True,text=True);time.sleep(4);print(p,r.returncode,[z for z in wins() if z[0] not in old]);shot(f'1{i}',0)
t=subprocess.Popen(['taskmgr','/7']);time.sleep(4);shot('20');key(0x5b);shot('21');key(0x1b)
print('\n'.join(f'{c} | {t} | {r}' for _,c,t,r in wins()))
subprocess.Popen(['explorer.exe','shell:::{3080F90E-D7AD-11D9-BD95-0000947B0257}']);time.sleep(1);shot('30',3);key(0x1b)
