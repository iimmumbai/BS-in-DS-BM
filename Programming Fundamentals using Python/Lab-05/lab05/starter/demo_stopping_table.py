# Run this once stopping.py passes its doctests. Double the speed: what happens to the stopping distance?
from stopping import stopping_distance

for speed in [30, 60, 90, 120]:
    distance = stopping_distance(speed)
    print(f"{speed:3d} km/h  {distance:5.1f} m")
