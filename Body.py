# Create body class and initialize variables
class Body:
    def __init__(self, posX, posY, veloX, veloY, mass, radius, colour):
        self.posX = posX
        self.posY = posY
        self.veloX = veloX
        self.veloY = veloY
        self.accX = 0
        self.accY = 0
        self.mass = mass
        self.radius = radius
        self.colour = colour

    def __str__(self):
        return f"{self.posX}, {self.posY}, {self.veloX}, {self.veloY}, {self.mass}, {self.radius}, {self.colour}"