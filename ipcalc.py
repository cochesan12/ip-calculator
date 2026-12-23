#!/usr/bin/env python3
import ipaddress, sys

if len(sys.argv) != 3:
    sys.exit("Uso: ipcalc.py <ip> <máscara o prefijo>")
try:
    net = ipaddress.IPv4Network(f"{sys.argv[1]}/{sys.argv[2]}", strict=False)
except ValueError as e:
    sys.exit(f"Error: {e}")
n, p = net.num_addresses, net.prefixlen
first, last = (net[0], net[-1]) if p >= 31 else (net[1], net[-2])
print(f"Red:       {net.network_address}/{p}\nMáscara:   {net.netmask}\nBroadcast: {net.broadcast_address if p < 31 else 'no aplica'}")
print(f"Hosts:     {n if p >= 31 else n - 2}\nRango:     {first} - {last}")
