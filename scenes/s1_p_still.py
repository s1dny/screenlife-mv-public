# choco=vlc   s1_2 without the scroll: the chat sits still. Fallback only, not part of the render
src=open('scenes/s1_2.py',encoding='utf8').read();n=src.count('notches(UP+DOWN)');assert n==1
exec(compile(src.replace('notches(UP+DOWN)','(lambda t:0)').replace("(11.12,MX,MY),(12.86,MX+2,MY+5)","(11.3,700,640),(12.2,690,632),(12.6,1180,840)"),'scenes/s1_2.py','exec'))
