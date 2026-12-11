# Lab 5's launch program, now importing the physics package
from physics import projectile_range

while True:
    try:
        speed = float(input("Launch speed (m/s): "))
        angle = float(input("Launch angle (degrees): "))
        distance = projectile_range(speed, angle)
    except ValueError as err:
        print("Cannot compute that:", err)
        continue
    break

print(f"The ball lands {distance:.1f} m away.")
