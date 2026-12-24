from s1_lib import *
desktop();clock('23:40')
pw='someone-1224';reg(r'SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System','dontdisplaylastusername',1,4,winreg.HKEY_LOCAL_MACHINE);ps('Remove-ItemProperty "HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" AutoAdminLogon,DefaultPassword -ea 0')
sc='8:vk32;'+';'.join(f'{12+i*.13:.2f}:{c}' for i,c in enumerate('someone-1223'))+';14:vk13;19:vk13;'+';'.join(f'{22+i*.13:.2f}:{c}' for i,c in enumerate(pw))+';24:vk13'
T(lockfilm,'out\\lock.mkv',30,sc,'assets/s1/lock.jpg','assets/s1/chat/a_sui.jpg',pw)
T(sh,'after')
