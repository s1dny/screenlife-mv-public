# choco=obsidian
import threading,time,os
T=time.time()
def dog():
    time.sleep(560)
    from lib import grab
    grab('out/dog.png');import faulthandler;faulthandler.dump_traceback(open('out/dog.txt','w'),all_threads=True);os._exit(0)
threading.Thread(target=dog,daemon=True).start()
from s7_lib import *
import s7_graph as Q
say=lambda *a:print(round(time.time()-T,1),*a,flush=True)
for j,fl in enumerate([('--enable-unsafe-swiftshader',),('--use-angle=d3d11-warp','--ignore-gpu-blocklist'),('--use-angle=d3d11','--ignore-gpu-blocklist')]):
    say(fl);o=notes(side=j==0,flags=fl,fresh=j==0);say('notes',o("(()=>{let g=S7.p[0].r.px.renderer.gl,e=g.getExtension('WEBGL_debug_renderer_info');return g.getParameter(e?e.UNMASKED_RENDERER_WEBGL:g.RENDERER)+' aa '+g.getContextAttributes().antialias})()"))
    def f(t):
        a=time.time();d=Q.dark(t);o(f"S7.theme({str(d).lower()})");b=time.time();P,C=Q.state(t);k=pack(P,C);x,y,z=Q.cam(t);c=time.time();o(f"S7.put(0,'{k}',{z},{x},{y},null,{Q.fade(t)})");e=time.time();o("S7.paint()");say(t,'theme %.2f calc %.2f put %.2f paint %.2f'%(b-a,c-b,e-c,time.time()-e))
    for i,t in enumerate([129.4,129.42,130.2,131,132,132.02,134,135.9]):f(t);grab(f'out/s{j}{i}.png')
    subprocess.run('taskkill /f /im obsidian.exe',shell=True,capture_output=True);time.sleep(3)
