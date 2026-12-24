"""a sound card for the rented PC, so that Audacity really plays"""
import subprocess,os,glob
T=r'C:\ProgramData\vbc';os.makedirs(T,exist_ok=True)
for v in(45,43):
    r=subprocess.run(['curl.exe','-fsSL','--retry','4','-o',T+'.zip',f'https://download.vb-audio.com/Download_CABLE/VBCABLE_Driver_Pack{v}.zip'])
    if r.returncode==0 and os.path.getsize(T+'.zip')>1e5:break
subprocess.run(['7z','x','-y','-o'+T,T+'.zip'],stdout=-3)
ps=lambda c:print(subprocess.run(['powershell','-NoProfile','-c',c],capture_output=True,text=True).stdout[-900:],flush=True)
for c in glob.glob(T+r'\*.cat'):ps(f"$c=(Get-AuthenticodeSignature '{c}').SignerCertificate;if($c){{$s=New-Object Security.Cryptography.X509Certificates.X509Store('TrustedPublisher','LocalMachine');$s.Open('ReadWrite');$s.Add($c);$s.Close();$c.Subject}}")
ps('Set-Service AudioEndpointBuilder -StartupType Automatic;Set-Service Audiosrv -StartupType Automatic;Start-Service Audiosrv')
try:subprocess.run([T+r'\VBCABLE_Setup_x64.exe','-i','-h'],cwd=T,timeout=60)
except Exception as e:print(e)
ps('sleep 4;Restart-Service -Force Audiosrv;sleep 2;Get-CimInstance Win32_SoundDevice|select Name,Status|ft|out-string;Get-Service Audiosrv|out-string')
