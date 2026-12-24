import sys;sys.path.insert(0,'.')
from lib import *
desktop();m=Mark();v=Visualizer();v.draw(83.6);os.makedirs('out',exist_ok=True);n=app('notepad.exe','Notepad',560,250,930,330)
for f in sorted(__import__('glob').glob('assets/pc/cand/*.jpg')):
    paper(f);m.paper(f);m.draw(0);time.sleep(.7);grab('out/s'+os.path.basename(f)[1:-4].replace('_','')+'.png')
    Image.open('out/s'+os.path.basename(f)[1:-4].replace('_','')+'.png').convert('RGB').resize((960,540),3).save('out/c'+os.path.basename(f)[:-4]+'.jpg');os.remove('out/s'+os.path.basename(f)[1:-4].replace('_','')+'.png')
