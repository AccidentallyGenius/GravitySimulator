import pygame # Import game engine for rendering and ease of development
from Body import Body
from Interacter import Interacter
from Collider import Collider, Merger
from RandColour import randColour

pygame.init() # Initialize engine

# Set simulator window dimensions
WIDTH = 1000
HEIGHT = 700

# Seconds of simulated time per real world second
TIME_SCALE = 1
SUBSTEP = 0.01

INPUT_DELAY = 0.1

# Create screen for simulator
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Gravity Simulator")
clock = pygame.time.Clock()

# Create font for display
font = pygame.font.Font(None, 24)

# Initialize Bodies
sun = Body(500, 350, 0, 0, 1000, 20, randColour())
planet1 = Body(700, 350, 0, 2, 1, 8, randColour())
planet2 = Body(300, 350, 1, 2, 10, 16, randColour())
bodies = [sun, planet1, planet2]

# Game loop conditions
running = True
pauseState = False
simulationTime = 0
inputTimer = 0
launching = False
launchBody = None
launchX = 0
launchY = 0

# Game loop
while running:
    # Get time since last frame in seconds
    dT = clock.tick(60) / 1000
    inputTimer += dT
    dT *= TIME_SCALE

    # Check if window has been exited
    for event in pygame.event.get():
        # End game loop
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                launchX, launchY = pygame.mouse.get_pos()
                launching = True

                launchBody = Body(launchX, launchY, None, None, 100, 10, randColour())
        if event.type == pygame.MOUSEWHEEL:
           if launching and launchBody is not None:
                if event.y > 0:
                    launchBody.radius += 1
                else:
                    launchBody.radius = max((launchBody.radius - 1), 10)
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and launching:
                mouseX, mouseY = pygame.mouse.get_pos()

                launchBody.veloX = (mouseX - launchX) * 0.5
                launchBody.veloY = (mouseY - launchY) * 0.5

                bodies.append(launchBody)
                launching = False
                launchBody = None

    keys = pygame.key.get_pressed()
    if inputTimer >= INPUT_DELAY:
        # Press SPACE to pause
        if keys[pygame.K_SPACE]:
            pauseState = not pauseState
        if keys[pygame.K_w]:
            TIME_SCALE = min((TIME_SCALE * 2), 1000)
        if keys[pygame.K_s]:
            TIME_SCALE = max((TIME_SCALE / 2), 0.125)
        if keys[pygame.K_r]:
            TIME_SCALE = 1
        if keys[pygame.K_a] and launching:
            launchBody.mass = max((launchBody.mass - 10), 10)
        if keys[pygame.K_d] and launching:
            launchBody.mass += 10

        inputTimer -= INPUT_DELAY

    if not pauseState:
        while dT > 0:
            # Divide movements into smaller chunks
            step = min(SUBSTEP, dT)

            # Calculate gravitational effects
            Interacter(bodies)

            # Apply effects for each body
            for body in bodies:
                # Apply acceleration to velocity
                body.veloX += body.accX * step
                body.veloY += body.accY * step
                # Apply velocity to position
                body.posX += body.veloX * step
                body.posY += body.veloY * step

            collision = True

            while collision:
                collision = False

                # Check for collisions
                for i in range(len(bodies)):
                    for j in range(i + 1, len(bodies)):
                        if Collider(bodies[i], bodies[j]):
                            newBody = Merger(bodies[i], bodies[j])
                            bodies.pop(j)
                            bodies.pop(i)
                            bodies.append(newBody)

                            collision = True
                            break

                    if collision:
                        break

            # Remove simulated step from remaining time
            dT -= step
            # Increase simulation time
            simulationTime += step

    if pauseState:
        state = "PAUSED"
    else:
        state = "RUNNING"

    # Update screen, draw updated bodies, and text
    screen.fill((0, 0, 0))
    timeText = font.render(f"Time: {simulationTime:.2f}s", True, (255, 255, 255))
    screen.blit(timeText, (30, 30))
    timeScale = font.render(f"Time Scale: {TIME_SCALE}x", True, (255, 255, 255))
    screen.blit(timeScale, (30, 55))
    stateText = font.render(f"State: {state}", True, (255, 255, 255))
    screen.blit(stateText, (30, 80))
    for body in bodies:
        pygame.draw.circle(screen, body.colour, (int(body.posX), int(body.posY)), body.radius)

    if launching:
        mouseX, mouseY = pygame.mouse.get_pos()
        pygame.draw.line(screen, (255, 255, 255), (launchX, launchY), (mouseX, mouseY), 2)
        pygame.draw.circle(screen, (255, 255, 255), (launchX, launchY), launchBody.radius)
        pygame.draw.circle(screen, (0, 0, 0), (launchX, launchY), (launchBody.radius - 2))

        launchRadius = font.render(f"Radius: {launchBody.radius}", True, (255, 255, 255))
        screen.blit(launchRadius, (890, 625))
        launchMass = font.render(f"Mass: {launchBody.mass}", True, (255, 255, 255))
        screen.blit(launchMass, (890, 650))

    # Update window
    pygame.display.flip()

# Kill engine
pygame.quit()