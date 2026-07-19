import math
from constants import G

def gravity_force(M, m, r):
    return G * M * m / r**2 

def gravity_acceleration(M, r):
    return G * M / r**2

def gravity_acceleration_vector(M,x,y):

    r = math.sqrt(x**2 + y**2)

    ax = -1*(G*M*x / r**3)
    ay = -1*(G*M*y / r**3)

    return(ax,ay)

def orbital_velocity(M,r):
    return math.sqrt(G * M / r)