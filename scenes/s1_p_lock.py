from s1_lib import *
desktop();clock('23:40')
pw='someone-1224'
sc='8:vk32;'+';'.join(f'{10.5+i*.12:.2f}:{c}' for i,c in enumerate(pw))+';12.6:vk13'
T(lockfilm,'out\\lock.mkv',20,sc,'assets/s1/lock.jpg','assets/s1/chat/a_sui.jpg',pw)
T(sh,'after')
