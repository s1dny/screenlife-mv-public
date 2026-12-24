"""runs on the Mac: uv run --with pillow python scenes/s7_cut.py look RUN [every]  = contact sheet of every filmed screen (look.jpg in RUN)
   ... s7_cut.py cut   = copy the screens named in SHOTS to assets/s7/vm/ and write cut.json [[song time, png], ...]"""
import sys,os,re,json,glob,shutil,bisect
from PIL import Image,ImageDraw
BE=[b for b in json.load(open('assets/data/song.json'))['beats'] if 117.6<b<123.6]                     # 0 = the drop, 16 = the end
# (beat, run folder pattern, VM second to start from, how many VM seconds pass in a song second)
SHOTS=[]
ROOT,O='out/','assets/s7/vm/'
def film(run):return[(float(m[1]),m[2]) for m in re.finditer(r'^([\d.]+) (f\d{5}) ',open(run+'/log.txt',errors='replace').read(),re.M) if os.path.exists(f'{run}/{m[2]}.png')]
def look(run,every=1):
    F=film(run)[::int(every)];n=8;W,H=240,149;im=Image.new('RGB',(n*W,(len(F)+n-1)//n*H));D=ImageDraw.Draw(im)
    for i,(t,f) in enumerate(F):
        a=Image.open(f'{run}/{f}.png').convert('RGB');z=a.size;a=a.resize((W-4,H-16));x,y=i%n*W,i//n*H;im.paste(a,(x,y+14));D.text((x+2,y+1),f'{t:.1f} {f} {z[0]}x{z[1]}',fill='yellow')
    im.save(run+'/look.jpg',quality=88);print(len(F),run+'/look.jpg',im.size)
def cut():
    shutil.rmtree(O,ignore_errors=True);os.makedirs(O);C=[]
    for k,(b,run,v,rate) in enumerate(SHOTS):
        run=sorted(glob.glob(ROOT+run))[-1];F=film(run);T=[t for t,_ in F];a=BE[int(b)]+(b-int(b))*(BE[int(b)+1]-BE[int(b)]) if b<len(BE)-1 else BE[-1];e=SHOTS[k+1][0] if k+1<len(SHOTS) else 99;last=None
        z=BE[int(e)]+(e-int(e))*(BE[int(e)+1]-BE[int(e)]) if e<len(BE)-1 else 124.6
        f=round(a*60)
        while f/60<z-1e-6:
            n=F[max(0,bisect.bisect_right(T,v+(f/60-a)*rate+1e-6)-1)][1]
            if n!=last:
                last=n;p=f'{k:02}_{n}.png'
                if not os.path.exists(O+p):
                    im=Image.open(f'{run}/{n}.png').convert('RGB')
                    if im.size!=(1920,1080):print('scaled',p,im.size);im=im.resize((1920,1080),3)      # what the monitor does with a low mode
                    im.save(O+p,optimize=True)
                C.append([round(f/60,4),p])
            f+=1
    json.dump(C,open(O+'cut.json','w'));print(len(C),'cuts',sum(os.path.getsize(O+x) for x in os.listdir(O))>>20,'MB')
if __name__=='__main__':globals()[sys.argv[1]](*sys.argv[2:])
