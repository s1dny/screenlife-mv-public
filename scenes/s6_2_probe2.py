from s6_2_lib import *
desktop(only=True);mpv()
for i in range(0,48,4):K['mpv'].go(R0+i/30+.004);shot(f'm{i:02d}')
