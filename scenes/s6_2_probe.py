# choco=vlc
from s6_2_lib import *
desktop(only=True);vlc();v=K['vlc'];L_=(12,13,14,17,18,25,26,33,34,40,41,48,56)
for m,d in(('a',.12),('b',.24),('c',.4)):
    for i in L_:v(f'seek {i}');time.sleep(d);shot(f'{m}{i}')
v('pause');time.sleep(.5)
for i in L_:v.web('seek',val=i);time.sleep(.24);shot(f'd{i}')
