# Define function to calculate effects of bodies upon each other
def Interacter(bodies):
    gravitationConstant = 1

    # Loop through each body
    for body in bodies:
        accX_total = 0
        accY_total = 0

        # Loop through all other bodies
        for other in bodies:
            if body == other:
                continue

            # Find displacement between bodies {sqrt[(x2-x1) + (y2-y1)]}
            dX = other.posX - body.posX
            dY = other.posY - body.posY
            displacement = (dX**2 + dY**2) ** 0.5

            if displacement == 0:
                continue

            # Find acceleration between bodies (GM/r^2)
            acceleration = gravitationConstant * other.mass / displacement**2

            # Unit vectors of displacement
            dX /= displacement
            dY /= displacement

            # Combine direction and acceleration to get net acceleration vector
            accX_total += acceleration * dX
            accY_total += acceleration * dY

        # Store net acceleration
        body.accX = accX_total
        body.accY = accY_total