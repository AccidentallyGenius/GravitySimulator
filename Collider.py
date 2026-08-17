def Collider(body1, body2):
    dX = body2.posX - body1.posX
    dY = body2.posY - body1.posY

    displacement = (dX**2 + dY**2) ** 0.5

    if displacement <= body1.radius + body2.radius:
        return True
    else:
        return False

from Body import Body

def Merger(body1, body2):
    combinedMass = body1.mass + body2.mass

    newPosX = (body1.posX * body1.mass + body2.posX * body2.mass) / combinedMass
    newPosY = (body1.posY * body1.mass + body2.posY * body2.mass) / combinedMass

    newVeloX = (body1.veloX * body1.mass + body2.veloX * body2.mass) / combinedMass
    newVeloY = (body1.veloY * body1.mass + body2.veloY * body2.mass) / combinedMass

    newRadius = (body1.radius**3 + body2.radius**3) ** (1 / 3)

    if body1.mass >= body2.mass:
        newColour = body1.colour
    else:
        newColour = body2.colour

    newBody = Body(newPosX, newPosY, newVeloX, newVeloY, combinedMass, newRadius, newColour)
    return newBody
