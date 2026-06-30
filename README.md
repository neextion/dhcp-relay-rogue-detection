# DHCP Relay Agent with Rogue Device Detection

A multi-subnet network lab built using Windows Server 2016 RRAS, simulating a real-world enterprise network with centralized DHCP and a Python-based security monitoring layer for rogue device detection.

## Project Overview

This project demonstrates how a centralized DHCP server can serve multiple subnets across a router boundary using a DHCP Relay Agent, combined with a Python script that monitors DHCP audit logs in real time and flags unauthorized devices based on MAC address whitelisting.

## Architecture

- **VM1 — Windows Server 2016**: DHCP Server with two scopes (Kolkata subnet and Delhi subnet), audit logging enabled
- **VM2 — Windows Server 2016**: RRAS configured as router with DHCP Relay Agent, bridging two subnets
- **VM3 — Windows 7**: Client machine on the remote subnet, receives IP via relay agent
- **Kali Linux**: Runs the Python monitoring script that reads DHCP audit logs and checks MAC addresses against a whitelist

## Network Design

| Subnet | Range | Gateway |
|--------|-------|---------|
| Kolkata (local) | 192.168.10.100 - 192.168.10.200 | 192.168.10.1 |
| Delhi (remote)  | 192.168.20.100 - 192.168.20.200 | 192.168.20.1 |

## How It Works

1. Client on the Delhi subnet broadcasts a DHCP Discover request
2. The Relay Agent on the router (VM2) forwards the request as a unicast packet to the central DHCP server (VM1)
3. The DHCP server responds with an offer, which is relayed back to the client
4. DHCP audit logging on the server records every lease event with the assigned MAC address
5. The Python script on Kali Linux continuously monitors this log file via a shared folder mount, comparing each MAC address against a known whitelist
6. Any device whose MAC address is not on the whitelist triggers a real-time alert in the terminal

## Files

- `dhcp_monitor.py` — Python script that parses the DHCP audit log and detects rogue devices
- `whitelist.txt` — List of approved MAC addresses

## Sample Output
## Skills Demonstrated

- Windows Server 2016 administration
- RRAS routing and DHCP Relay Agent configuration
- Multi-subnet network design
- DHCP audit log analysis
- Python scripting for security automation
- MAC-based access control concepts

## Author

Deeproneel — Network Engineering & Cybersecurity Student
