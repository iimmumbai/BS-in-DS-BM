# Which launch angle throws furthest?
from physics import projectile_range

for angle in range(15, 90, 15):
    distance = projectile_range(20, angle)
    print(f"{angle:2d}°  {distance:5.1f} m")
