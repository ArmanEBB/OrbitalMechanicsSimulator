from constants import *
from physics import *

satellite_mass = 1000

distance = EARTH_RADIUS + 400000

force = gravity_force(EARTH_MASS, satellite_mass, distance)

acceleration = gravity_acceleration(EARTH_MASS, distance)

print(f"Distance : {distance/1000:.0f} km")
print(f"Gravity Force : {force:.2f} N")
print(f"Acceleration : {acceleration:.3f} m/s²")