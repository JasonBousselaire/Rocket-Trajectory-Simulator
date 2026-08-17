import numpy as np
import matplotlib.pyplot as plt

from main import simulate


time, x_history, y_history, z_history, vX_history, vY_history, vZ_history, aX_history, aY_history, aZ_history, radial_vel_history,mass_history = simulate()


# Position
x = np.array(x_history)
y = np.array(y_history)
z = np.array(z_history)

radius = np.sqrt(x**2 + y**2 + z**2)
altitude = radius - 6371000


# Velocity
vX = np.array(vX_history)
vY = np.array(vY_history)
vZ = np.array(vZ_history)



velocity = np.sqrt(vX**2 + vY**2 + vZ**2)
radial_velocity = np.array(radial_vel_history)
tangential_velocity = np.sqrt(np.maximum(velocity**2 - radial_velocity**2,0))

#path angle
flight_path_angle = np.arctan2(radial_velocity,tangential_velocity)

#acceleration 
aX = np.array(aX_history)
aY = np.array(aY_history)
aZ = np.array(aZ_history)

acceleration = np.sqrt(aX**2 + aY**2 + aZ**2)

#downrange analysis
earth_radius = 6371000
central_angle = np.arccos(np.clip(x / radius, -1, 1))
downrange_distance = earth_radius * central_angle


fig, axes = plt.subplots(4, 1, figsize=(10, 12))

# Altitude
axes[0].plot(time, altitude / 1000)
axes[0].set_xlabel("Time (s)")
axes[0].set_ylabel("Altitude (km)")
axes[0].set_title("Rocket Altitude vs. Time")
axes[0].grid()

# Velocity
axes[1].plot(time, velocity / 1000, label="Total Velocity")
axes[1].plot(time, radial_velocity / 1000, label="Radial Velocity")
axes[1].plot(time, tangential_velocity / 1000, label="Tangential Velocity")

axes[1].set_xlabel("Time (s)")
axes[1].set_ylabel("Velocity (km/s)")
axes[1].set_title("Rocket Velocity Components")
axes[1].legend()
axes[1].grid()


# Acceleration
axes[2].plot(time, acceleration)
axes[2].set_xlabel("Time (s)")
axes[2].set_ylabel("Acceleration (m/s²)")
axes[2].set_title("Rocket Acceleration vs. Time")
axes[2].grid()

# Flight Path Angle
axes[3].plot(time, np.rad2deg(flight_path_angle))
axes[3].set_xlabel("Time (s)")
axes[3].set_ylabel("Flight Path Angle (degrees)")
axes[3].set_title("Rocket Flight Path Angle vs. Time")
axes[3].grid()
plt.tight_layout()
plt.show()


fig2, axes2 = plt.subplots(1, 1, figsize=(10, 12))

# Trajectory
axes2.plot(downrange_distance / 1000, altitude / 1000)
axes2.set_xlabel("Downrange Distance (km)")
axes2.set_ylabel("Altitude (km)")
axes2.set_title("Rocket Trajectory")
axes2.grid()

plt.tight_layout()
plt.show()
