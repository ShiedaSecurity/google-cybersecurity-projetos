import sys
from scapy.all import IP,TCP,Raw,wrpcap,ICMP
pk=[];t=[1669207114.0]
def add(p):
    t[0]+=0.01; p.time=t[0]; pk.append(p)
def http(cli,cport,srv,ua,host='opensource.google.com'):
    c,s=1000,5000
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='S',seq=c))
    add(IP(src=srv,dst=cli)/TCP(sport=80,dport=cport,flags='SA',seq=s,ack=c+1))
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='A',seq=c+1,ack=s+1))
    req=f'GET / HTTP/1.1\r\nHost: {host}\r\nUser-Agent: {ua}\r\nAccept: */*\r\n\r\n'.encode()
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='PA',seq=c+1,ack=s+1)/Raw(req))
    resp=b'HTTP/1.1 301 Moved Permanently\r\nLocation: https://opensource.google/\r\nContent-Type: text/html\r\nContent-Length: 0\r\n\r\n'
    add(IP(src=srv,dst=cli)/TCP(sport=80,dport=cport,flags='PA',seq=s+1,ack=c+1+len(req))/Raw(resp))
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='A',seq=c+1+len(req),ack=s+1+len(resp)))
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='FA',seq=c+1+len(req),ack=s+1+len(resp)))
    add(IP(src=srv,dst=cli)/TCP(sport=80,dport=cport,flags='FA',seq=s+1+len(resp),ack=c+2+len(req)))
    add(IP(src=cli,dst=srv)/TCP(sport=cport,dport=80,flags='A',seq=c+2+len(req),ack=s+2+len(resp)))
http('172.21.224.2',49652,'142.250.1.139','curl/7.74.0')
http('172.21.224.5',51000,'142.250.1.102','Mozilla/5.0 (Windows NT 10.0; Win64; x64)')
http('172.21.224.7',52000,'142.250.1.139','Wget/1.21.2')
wrpcap(sys.argv[1],pk)
