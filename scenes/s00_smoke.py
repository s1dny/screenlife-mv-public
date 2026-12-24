import sys;sys.path.insert(0,'.')
from lib import *
desktop();clock('02:41',25);n=app('notepad.exe','Notepad',560,250,930,330);alpha(n,0)
s=Show(83,85);s.add(Mark(),Visualizer(),Sheep(),Nag());s.open(83.05,n);s.type('v1');s.cursor([(83,900,700),(83.6,700,480),(85,1000,520)]);s.run()
