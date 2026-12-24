"""python run.py script.py: runs it with its output in out/log.txt; ends when the script ends, even if programs it started stay open. The log is written outside out/ first, so nothing keeps out/ busy"""
import sys,subprocess,os,threading,time
L=os.path.join(os.environ.get('RUNNER_TEMP','.'),f'log{os.getpid()}.txt');f=open(L,'wb');p=subprocess.Popen([sys.executable,sys.argv[1]],stdin=-3,stdout=f,stderr=f);r=open(L,'rb');q=0
while q is not None:
    q=p.poll();b=r.read()
    if q is None:q=0
    else:q=None
    if b:
        sys.stdout.buffer.write(b);sys.stdout.flush();os.makedirs('out',exist_ok=True);open('out/log.txt','ab').write(b)
    if q is not None:time.sleep(.5)
open('out/log.txt','ab').write(b'exit %d\r\n'%p.returncode);print('exit',p.returncode);sys.stdout.flush();os._exit(p.returncode&0xff and 1)
