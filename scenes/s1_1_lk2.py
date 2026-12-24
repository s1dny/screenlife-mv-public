from s1_lib import *
desktop();clock('23:40')
pw='someone-1224';reg(r'SOFTWARE\Microsoft\Windows\CurrentVersion\Policies\System','dontdisplaylastusername',1,4,winreg.HKEY_LOCAL_MACHINE);ps('Remove-ItemProperty "HKLM:\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\Winlogon" AutoAdminLogon,DefaultPassword -ea 0')
sc='8:vk32;14:vk9;16:vk32;'+';'.join(f'{22+i*.12:.2f}:{c}' for i,c in enumerate('someone-1225'))+';24:vk13;27:vk13;'+';'.join(f'{29+i*.12:.2f}:{c}' for i,c in enumerate(pw))+';31:vk13'
T(lockfilm,'out\\lock.mkv',38,sc,'assets/s1/lock.jpg',None,pw)
T(sh,'after')
