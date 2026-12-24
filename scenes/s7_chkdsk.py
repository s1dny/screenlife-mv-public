"""plays back what chkdsk printed for this disk a moment ago (C:\\s7\\chk.txt), a chunk at a time, when the show says so"""
import socket,sys
s=socket.create_connection(('127.0.0.1',int((sys.argv+[0]*3)[2] or 5788)));o=sys.stdout.buffer
while 1:
    n=b''
    while not n.endswith(b'\n'):
        d=s.recv(1)
        if not d:sys.exit()
        n+=d
    if n==b'end\n':break
    a,b=map(int,n.split());o.write(open((sys.argv+[r'C:\s7\chk.txt'])[1],'rb').read()[a:b]);o.flush();s.sendall(b'k')
