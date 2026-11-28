# Sensor data report: Lab 2 case study
# Raw log: sensor id, time, room, temperature in °C

LOG = """\
S01,09:00,Server room,22.5
S02,09:00,Lab A,20.1
S03,09:00,Lab B,24.6
S05,09:00,Library,21.0
S01,09:15,Server room,23.1
S02,09:15,Lab A,20.4
S03,09:15,Lab B,25.2
S01,09:30,Server room,23.8
S03,09:30,Lab B,24.9
S05,09:30,Library,21.4
S01,09:45,Server room,24.4
S02,09:45,Lab A,20.9
S03,09:45,Lab B,25.7
"""
EXPECTED = {"S01", "S02", "S03", "S04", "S05"}

# Step 1 and 2: parse every line and group readings by sensor
sensors = {}
for line in LOG.strip().splitlines():
    sensor_id, time, room, temp = line.split(",")
    record = sensors.setdefault(sensor_id, {"room": room, "readings": []})
    record["readings"].append(float(temp))

# Step 3 and 4: summary statistics in a formatted report
print("SENSOR REPORT · 3 December 2026")
print(f"{'ID':<4} {'Room':<12} {'n':>2} {'Avg':>6} {'Min':>6} {'Max':>6}")
print("-" * 41)
for sensor_id in sorted(sensors):
    room = sensors[sensor_id]["room"]
    temps = sensors[sensor_id]["readings"]
    avg = sum(temps) / len(temps)
    lo, hi = min(temps), max(temps)
    print(f"{sensor_id:<4} {room:<12} {len(temps):>2} {avg:>6.1f} {lo:>6.1f} {hi:>6.1f}")

# Step 5: which sensors went silent?
missing = EXPECTED - set(sensors)
print("-" * 41)
print("Missing sensors:", sorted(missing))
