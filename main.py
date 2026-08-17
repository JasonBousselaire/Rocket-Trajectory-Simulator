import numpy as np
import scipy
import matplotlib.pyplot as plt 
def simulate():
#starting conditions
    earth_radius = 6371000
    #position
    x=earth_radius
    y=0
    z=0
    #velocity
    vX=0
    vY=0
    vZ=0

    # rocket parameters (Saturn V in this case)
    rocket_mass = 2938315    #kg 
    fuel_mass= 2684272       #kg 
    empty_mass = rocket_mass-fuel_mass
    rocket_diameter=10     #meters 
    area = np.pi * (rocket_diameter / 2)**2

    #drag conditions
    Cd=0
    rho0=1.225
    scale_height=8500



    thrust = 35100000          #newtons
    burn_time = 165      #seconds   

    #gravity turn conditions
    pitch_angle=0
    pitch_rate=np.deg2rad(0.45)
    pitch_start=10

    #gravitational calculations
    G = 6.67430e-11
    M = 5.972e24       #earth mass in kg     

    #settings
    dt=0.01
    time = np.arange(0, 165,dt)

    #current state
    mass=rocket_mass

    #storing results
    x_history=[]
    y_history=[]
    z_history=[]

    vX_history=[]
    vY_history=[]
    vZ_history=[]

    aX_history=[]
    aY_history=[]
    aZ_history=[]

    radial_vel_history=[]

    mass_history=[]
    mass_flow_rate=fuel_mass/burn_time
    for t in time:
        r=np.sqrt(x**2+y**2+z**2)

        #calculating drag
        altitude=r-earth_radius
        rho=rho0*np.exp(-altitude/scale_height)


        #gravity
        gravity_x = -G * M * x / r**3
        gravity_y = -G * M * y / r**3
        gravity_z = -G * M * z / r**3

        #update mass
        if t < burn_time:
            mass = rocket_mass - mass_flow_rate * t
        else:
            mass = empty_mass

        #pitching rocket horizontal
        if t > pitch_start:
                pitch_angle = min(pitch_angle + pitch_rate * dt, np.pi / 2)

        thrust_z=0
        if t < burn_time:

            thrust_accel = thrust / mass

            # Radial unit vector
            radial_x = x / r
            radial_y = y / r

            # Tangential unit vector
            tangential_x = -y / r
            tangential_y = x / r

            # Thrust direction
            thrust_x = thrust_accel * (np.cos(pitch_angle) * radial_x+ np.sin(pitch_angle) * tangential_x)

            thrust_y = thrust_accel * (np.cos(pitch_angle) * radial_y+ np.sin(pitch_angle) * tangential_y)

        else:
            thrust_x = 0
            thrust_y = 0
            thrust_z=0
        

        
        

        

        velocity = np.sqrt(vX**2 + vY**2 + vZ**2)
        if velocity>0:
            drag_force=0.5*rho*Cd*area*velocity**2
            drag_x = -drag_force * (vX / velocity)
            drag_y = -drag_force * (vY / velocity)
            drag_z = -drag_force * (vZ / velocity)
        else:
             drag_x=0
             drag_y=0
             drag_z=0
        #actual acceleration calculations
        acceleration_x=thrust_x+gravity_x+(drag_x/mass)
        acceleration_y=thrust_y+gravity_y+(drag_y/mass)
        acceleration_z=thrust_z+gravity_z+(drag_z/mass)

        #velocity update
        vX+=acceleration_x*dt
        vY+=acceleration_y*dt
        vZ+=acceleration_z*dt

        #radial velocity
        radial_velocity = (x*vX + y*vY + z*vZ) / r
        #and tangential


        #position update
        x+=vX*dt
        y+=vY*dt
        z+=vZ*dt

        #add to storage
        radial_vel_history.append(radial_velocity)


        aX_history.append(acceleration_x)
        aY_history.append(acceleration_y)
        aZ_history.append(acceleration_z)

        x_history.append(x)
        y_history.append(y)
        z_history.append(z)

        vX_history.append(vX)
        vY_history.append(vY)
        vZ_history.append(vZ)
        mass_history.append(mass)
    return time, x_history, y_history, z_history, vX_history, vY_history, vZ_history, aX_history, aY_history, aZ_history,radial_vel_history, mass_history
    
