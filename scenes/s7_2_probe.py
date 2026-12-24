# choco=irfanview   how finely can the viewers zoom?
import sys;sys.path[:0]=['.','scenes']
from lib import *
import glob
desktop();os.makedirs(r'C:\t',exist_ok=True);shutil.copy('assets/you/IMG_0432.jpg',r'C:\t\IMG_0432.jpg')
IV=r'C:\Program Files\IrfanView\i_view64.exe';b=open(IV,'rb').read()
for e,p in(('utf-16le',rb'(?:[\x20-\x7e]\x00){4,}'),('latin1',rb'[\x20-\x7e]{4,}')):
    for m in re.findall(p,b):
        x=m.decode(e)
        if re.search('zoom|wheel',x,re.I):print(e[:3],x[:160])
for f in glob.glob(r'C:\Program Files\IrfanView\*.txt'):
    for l in open(f,errors='replace'):
        if re.search('zoom|wheel',l,re.I):print(os.path.basename(f),l.strip()[:200])
os.makedirs(os.environ['APPDATA']+r'\IrfanView',exist_ok=True)
open(os.environ['APPDATA']+r'\IrfanView\i_view64.ini','w').write('[WinPosition]\nMaximized=1\n[Viewing]\nFitWindowOption=4\nUseResample=1\nShowToolbar=1\nBackColor=0\nZoomFactor='+os.environ.get('ZF','1')+'\nZoomOption='+os.environ.get('ZO','0')+'\n[Language]\nDLL=ENGLISH\n')
def tt(h):t=C.create_unicode_buffer(300);u.GetWindowTextW(h,t,300);return t.value
h=app([IV,r'C:\t\IMG_0432.jpg'],'IMG_0432',0,0,1920,1040);time.sleep(1);u.ShowWindow(h,3);front(h);time.sleep(1);print(tt(h));grab('out/iv0.png');move(900,500)
for n in range(4):key(0x6B);time.sleep(.4);print('plus',tt(h))
for d in(120,120,30,30,30,30):_k(17,0,0);_m(0x800,d);_k(17,0,2);time.sleep(.4);print('ctrl wheel',d,tt(h))
grab('out/iv1.png');close(h);time.sleep(1)
p=subprocess.Popen(r'rundll32.exe "C:\Program Files\Windows Photo Viewer\PhotoViewer.dll", ImageView_Fullscreen C:\t\IMG_0432.jpg');time.sleep(5);print(wins()[:4])
try:
    h=win('Windows Photo Viewer',8);u.ShowWindow(h,3);front(h);time.sleep(1.5);grab('out/pv0.png');move(900,500)
    for i,d in enumerate((120,30,30,12,12,12)):_m(0x800,d);time.sleep(.7);grab(f'out/pv{i+1}.png')
except SystemExit as e:print(str(e)[:300]);grab('out/pvfail.png')
print(open(os.environ['APPDATA']+r'\IrfanView\i_view64.ini').read())
