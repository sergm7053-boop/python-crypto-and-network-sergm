from scapy.all import *

# Укажите имя сетевого интерфейса
pkts = sniff(filter="tcp[tcpflags] == 2", prn=lambda x: x.summary())
