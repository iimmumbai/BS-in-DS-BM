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
    try:
        time, ip, port = line.split(",")
        port = int(port)
    except ValueError:
        skipped += 1
        continue

    # Step 2: membership tests with sets
    if ip in BLOCKLIST:
        dropped += 1
        continue
    if port in SENSITIVE_PORTS:
        # Step 3: frequency counting with a dictionary
        hits[ip] = hits.get(ip, 0) + 1

# Step 4: rank sources from most to fewest hits
ranked = sorted(hits, key=hits.get, reverse=True)

# Step 5: the report
print("FIREWALL REPORT · 9 December 2026")
print(f"Records: {len(records)}   skipped: {skipped}   dropped: {dropped}")
print(f"{'Rank':<6}{'Source IP':<16}{'Hits':>5}")
for rank, ip in enumerate(ranked, start=1):
    print(f"{rank:<6}{ip:<16}{hits[ip]:>5}")

to_block = []
for ip in ranked:
    if hits[ip] >= THRESHOLD:
        to_block.append(ip)
print("Add to blocklist:", ", ".join(to_block))
