# choco=audacity
from s6_lib import *
threading.Timer(150,lambda:(grab('out/p_end.png'),os._exit(1))).start()
res();desktop();a=Aud(130,90,1640,830);shot('a0');a('Help: Command=Help',1);shutil.copy('assets/s6/vocal.wav',DESK+'\\v.wav');a('Import2: Filename="%s"'%(DESK+'\\v.wav'),1);a('SelectAll:');a('SetTrack: Name="vocal 24 dec" Height=330',1);a('SelectTime: Start=0 End=2.5');a('ZoomSel:');shot('a1')
for i,(w,b,e) in enumerate((('work',.08,.22),('hard',.26,.4))):a(f'SelectTime: Start={b} End={e}');a('AddLabel:',1);a(f'SetLabel: Label={i} Text="{w}"',1)
shot('a2');t=time.time();[a(f'SelectTime: Start=1 End={1+i/50}') for i in range(20)];print('ms',(time.time()-t)*50);shot('a3');a('SelectTracks: Track=0 TrackCount=1');a('SelectTime: Start=.5 End=1');a('Amplify: Ratio=9 AllowClipping=1',1);shot('a4');print('OK',flush=True);os._exit(0)
