# Firewall log filter: Lab 4 case study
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

# Step 1: parse each record, skipping any that are malformed
hits = {}            # source IP -> suspicious packets
dropped = skipped = 0   # packets dropped, records skipped
records = LOG.strip().splitlines()
for line in records:
    # TODO: try to split the line into time, ip, port and make port an int.
    #       On ValueError, count it in skipped and continue.

    # Step 2: TODO: if ip is in BLOCKLIST, count it in dropped and continue
    # Step 3: TODO: if port is in SENSITIVE_PORTS, add 1 to hits[ip]
    #         Hint: hits.get(ip, 0) gives 0 the first time an IP appears
    pass

# Step 4: TODO: ranked = the IPs in hits, sorted by hit count, highest first
#         Hint: sorted(hits, key=hits.get, reverse=True)

# Step 5: TODO: print the report: counts, a ranked table, and the IPs
#         with at least THRESHOLD hits to add to the blocklist
