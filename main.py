import matplotlib.pyplot as plt
import pandas as pd
from constants import *
from physics import *

satellite_mass = 1000

initial_r = EARTH_RADIUS + 400000

t = 0
dt = 1

x = EARTH_RADIUS + 1200000
y = 0

radius = math.sqrt(x**2 + y**2)

vx = 0
vy = orbital_velocity(EARTH_MASS,radius) 


x_history = []
y_history = []
vx_history = []
vy_history = []
t_history = []


simulation_time = 12000

for i in range(simulation_time):
    ax , ay = gravity_acceleration_vector(EARTH_MASS, x, y)

    vx += ax * dt
    vy += ay * dt

    
    

    x += vx * dt
    y += vy * dt

    


    x_history.append(x)
    y_history.append(y)
    vx_history.append(vx)
    vy_history.append(vy)
    t_history.append(t)

    t += dt
    distance = (x**2 + y**2)**0.5
    if (distance < EARTH_RADIUS):
        break
    

df = pd.DataFrame({
    "time": t_history,
    "x": x_history,
    "y": y_history,
    "vx": vx_history,
    "vy": vy_history,
})

df["velocity"] = (df["vx"]**2 + df["vy"]**2)**0.5

df["radius"] = (df["x"]**2 + df["y"]**2)**0.5

df["altitude"] = df["radius"] - EARTH_RADIUS

df["kinetic_energy"] = 0.5 * satellite_mass * df["velocity"]**2

df["potential_energy"] = (-G * EARTH_MASS * satellite_mass / df["radius"])

df["total_energy"] = (df["kinetic_energy"] + df["potential_energy"])


print(df)

df.to_csv(
    "CSV_data/orbit_data.csv",
    index=False
)



plt.plot(x_history, y_history)

circle = plt.Circle(
    (0, 0),
    EARTH_RADIUS,
    color="green",
    fill=True,
    alpha = 0.3,
    linewidth=2
)

plt.gca().add_patch(circle)
plt.axis("equal")
plt.title("Satellite Orbit Around Earth")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.show()




plt.figure(figsize=(12,6))

plt.plot(df["time"], df["kinetic_energy"], label="Kinetic")
plt.plot(df["time"], df["potential_energy"], label="Potential")
plt.plot(df["time"], df["total_energy"], label="Total")

plt.xlabel("Time (s)")
plt.ylabel("Energy (J)")
plt.title("Energy vs Time")

plt.grid(True)
plt.legend()

plt.show()