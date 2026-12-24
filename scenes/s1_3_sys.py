"""runs as SYSTEM: films the input desktop in memory until the shutdown screen has been up for a while, each saved as it comes; s1_3_guard.py sends them"""
import sys,os;sys.path[:0]=['.','scenes'];T=sys.argv[1]
sys.stdout=sys.stderr=open('out/sys.log','w',buffering=1)
import time,ctypes as C,ctypes.wintypes as W,subprocess,numpy as np,threading
from s1_sys import attach
import lib
from lib import Dup,DIB,u,g
from PIL import Image
k=C.WinDLL('kernel32');k.SetProcessShutdownParameters(0x100,1)
os.makedirs('out/down',exist_ok=True);ix=open('out/down/index.txt','w',buffering=1);t00=[None];import queue;Q=queue.Queue()
def save():
    while (z:=Q.get()):
        i,t,x=z;t00[0]=t00[0] or t;Image.fromarray(x).save(f'out/down/{i:03}.jpg',quality=95,subsampling=0);ix.write(f'{i:03}.jpg {t-t00[0]:.3f}\n')
th=threading.Thread(target=save);th.start();print('READY',flush=True)
n=0;t0=time.monotonic();a=np.zeros((1080,1920,4),np.uint8);dup=None;last='';lt=0;held=0;since=None
try:
    while (t:=time.monotonic()-t0)<120:
        if t-lt>.05:
            lt=t;_,nm=attach()
            if nm!=last:print(round(t,3),'desktop',nm);last=nm;dup=None;Dup.one=None;since=t if nm.lower()=='winlogon' else None
        try:
            dup=dup or Dup.get(True)
            if dup.read(a) and (os.path.exists('out/go') or since) and n<300:Q.put((n,t,a[...,2::-1].copy()));n+=1
        except Exception as e:print(round(t,3),'dup',repr(e));dup=None;Dup.one=None;time.sleep(.02)
        time.sleep(.004)
except BaseException as e:print('ERR',repr(e))
Q.put(None);th.join();print('frames',n)
