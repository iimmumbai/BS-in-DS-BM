# Parse one line from a sensor log
line = "S03,2026-12-03 09:15,  lab b ,24.75\n"

sensor_id, timestamp, room, temp = line.strip().split(",")
room = room.strip().title()
date, time = timestamp.split()
temp_c = float(temp)
temp_f = temp_c * 9 / 5 + 32

print(f"{sensor_id} | {room:<8} | {time} | {temp_c:5.1f} °C | {temp_f:5.1f} °F")
