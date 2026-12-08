# Firewall v2 (take-home solution): most-targeted ports and silent blocklist entries
# Each record: time, source IP address, destination port

LOG = """\
09:00:28,192.0.2.200,53
09:00:56,203.0.113.7,22
09:01:30,198.51.100.23,3389
09:01:38,192.0.2.44,23
09:01:51,198.51.100.23,22
09:02:22,203.0.113.7,53
09:02:50,203.0.113.7,3389
09:03:28,198.51.100.23,3389
09:03:48,192.0.2.10,443
09:03:59,192.0.2.44,23
09:04:12,198.51.100.23,ssh
09:04:29,203.0.113.7,3389
09:05:07,203.0.113.7,22
09:05:27,203.0.113.7,22
09:05:56,203.0.113.7,3389
09:06:21,198.51.100.23,3389
09:06:48,198.51.100.23,22
09:07:05,198.51.100.5,80
09:07:17,203.0.113.90,23
09:07:25,203.0.113.7,22
09:07:39,203.0.113.7,22
09:07:51,203.0.113.90,23
09:08:08,192.0.2.10,443
09:08:25,198.51.100.5,53
09:08:28,198.51.100.23,3389
09:08:55,192.0.2.44
09:09:02,203.0.113.7,3389
09:09:42,203.0.113.90,23
09:09:56,203.0.113.90,443
09:10:15,192.0.2.200,53
09:10:36,198.51.100.23,22
09:10:39,192.0.2.44,22
09:10:51,198.51.100.23,22
09:11:20,198.51.100.5,80
09:11:57,192.0.2.44,3389
09:12:23,192.0.2.44,22
09:13:02,192.0.2.44,3389
09:13:25,192.0.2.10,443
09:13:36,203.0.113.7,3389
09:14:11,203.0.113.7,3389
"""
BLOCKLIST = {"203.0.113.7", "192.0.2.99"}   # known attackers: drop at once
SENSITIVE_PORTS = {22, 23, 3389}             # SSH, Telnet, Remote Desktop
THRESHOLD = 5                                # hits before we block an IP

port_hits = {}       # port -> packets aimed at it
seen = set()         # every source IP that appears in the log
for line in LOG.strip().splitlines():
    try:
        time, ip, port = line.split(",")
        port = int(port)
    except ValueError:
        continue
    seen.add(ip)
    port_hits[port] = port_hits.get(port, 0) + 1

print("Most-targeted ports:")
for port in sorted(port_hits, key=port_hits.get, reverse=True):
    print(f"  {port:>5}  {port_hits[port]:>3} packets")

silent = BLOCKLIST - seen
print("Blocklisted but not seen today:", ", ".join(sorted(silent)))
