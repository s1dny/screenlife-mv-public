import sys;sys.path.insert(0,'.')
from lib import *
desktop();m=Mark();h=app('notepad.exe','Notepad',560,250,930,330);alpha(h,0)
s=Show(100,178);s.add(m,Visualizer(),Sheep(),Nag());s.open(100.1,h);s.at(163.8,lambda:(paper('assets/wall_dawn.jpg'),m.paper('assets/wall_dawn.jpg')),.5);s.cursor([(100,900,700)]);s.run()
