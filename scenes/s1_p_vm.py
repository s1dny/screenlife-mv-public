from s1_lib import *
print(ps("Get-WindowsFeature Hyper-V*,*Hypervisor*|ft -a|out-string -w 200;Get-WindowsOptionalFeature -Online|?{$_.FeatureName -match 'Hyper|Virtual'}|ft FeatureName,State|out-string;(gcim Win32_ComputerSystem).HypervisorPresent;gcim Win32_Processor|select Name,VirtualizationFirmwareEnabled,VMMonitorModeExtensions,NumberOfLogicalProcessors|fl|out-string;Get-Service vmms,vmcompute|ft|out-string;Get-Volume|ft|out-string"))
q=r'C:\Program Files\qemu\qemu-system-x86_64.exe'
print(os.path.exists(q))
for a in('whpx,kernel-irqchip=off','whpx'):
    try:r=subprocess.run([q,'-accel',a,'-M','q35','-m','1G','-display','none','-serial','none','-monitor','none'],capture_output=True,text=True,timeout=12);print(a,r.returncode,r.stderr[:500])
    except subprocess.TimeoutExpired as e:print(a,'RUNS',e.stderr)
