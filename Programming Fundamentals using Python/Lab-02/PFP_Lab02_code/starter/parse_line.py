# Parse one line from a sensor log
line = "S03,2026-12-03 09:15,  lab b ,24.75\n"

# TODO 1: strip the newline and split on commas into four variables
#         sensor_id, timestamp, room, temp

# TODO 2: tidy room: remove the spaces around it and make it Title Case

# TODO 3: split timestamp into date and time

# TODO 4: convert temp to a float, and also work out °F = °C * 9 / 5 + 32

# TODO 5: print   S03 | Lab B    | 09:15 |  24.8 °C |  76.5 °F
