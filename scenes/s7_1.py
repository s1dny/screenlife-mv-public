# (no extra programs) the second drop: the PC dies. Every picture is a real screen of a real Windows 10 in a virtual machine that really bugchecked and rebooted (scenes/s7_vm.py), chosen by scenes/s7_cut.py; assets/s7/vm/cut.json says which and when
import sys;sys.path[:0]=['.','scenes']
from lib import *
T0,T1=7059/60,7409/60                                       # 117.65 123.483
D='assets/s7/vm/';CUT=json.load(open(D+'cut.json')) if os.path.exists(D+'cut.json') else [];CUT or print('NO FOOTAGE YET: black');A=[a for a,_ in CUT];last=[None,None]
def pic(n):
    if last[0]!=n:last[:]=[n,np.asarray(Image.open(D+n).convert('RGB'))]
    return last[1]
def scr(v,p):
    t=round((T0-1+(T1-T0+2)*p)*60)/60                       # post gives p, the frame grid gives t
    return pic(CUT[max(0,bisect.bisect_right(A,t+1e-3)-1)][1]) if CUT else np.zeros((1080,1920,3),np.uint8)
res();s=Show(T0,T1);s.post(T0-1,T1+1,scr);s.run()
