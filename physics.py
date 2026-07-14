from constants import G

def gravity_force(M, m, r):
    return G * M * m / r**2 

def gravity_acceleration(M, r):
    return G * M / r**2