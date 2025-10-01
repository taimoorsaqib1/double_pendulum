import pygame
import math

# --- Config ---
# Desktop defaults but support mobile portrait window
MOBILE = True
if MOBILE:
    WIDTH, HEIGHT = 390, 844  # typical portrait mobile size (narrow & tall)
else:
    WIDTH, HEIGHT = 800, 600
FPS = 60
G = 9.81  # gravity
TIME_SCALE = 8 # multiply dt to speed up/slow down simulation (increased to speed up)
DAMPING = 0.999  # per-frame damping on angular velocities (close to 1.0)

# Pendulum lengths & masses
# Pendulum lengths & masses (scale lengths for mobile)
base_len = 150
scale = 0.7 if MOBILE else 1.0
L1, L2 = int(base_len * scale), int(base_len * scale)
M1, M2 = 10, 10

# Initial angles (radians)
a1 = math.pi / 2
a2 = math.pi / 4

# Angular velocities
a1_v, a2_v = 0, 0

# History trail
trail = []

# Origin for the first pivot (center top area for mobile)
ORIGIN_X = WIDTH // 2
ORIGIN_Y = int(HEIGHT * 0.15)  # place pivot near top (15% down)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
# trail surface for alpha fading effect
trail_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
font = pygame.font.SysFont(None, 24)
clock = pygame.time.Clock()

running = True
while running:
    # dt in seconds (time since last frame). Use clock.tick to cap FPS
    dt_ms = clock.tick(FPS)
    dt = dt_ms / 1000.0
    # Prevent very large timesteps (e.g., when debugging or window was inactive)
    if dt > 0.05:
        dt = 0.05
    # gradient background
    for i in range(HEIGHT):
        t = i / HEIGHT
        r = int(18 + (40 - 18) * t)
        g = int(20 + (60 - 20) * t)
        b = int(30 + (80 - 30) * t)
        pygame.draw.line(screen, (r, g, b), (0, i), (WIDTH, i))

    # slightly fade the trail surface each frame
    trail_surf.fill((0, 0, 0, 18))  # low alpha to slowly fade

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # --- Physics ---
    num1 = -G * (2 * M1 + M2) * math.sin(a1)
    num2 = -M2 * G * math.sin(a1 - 2 * a2)
    num3 = -2 * math.sin(a1 - a2) * M2
    num4 = a2_v**2 * L2 + a1_v**2 * L1 * math.cos(a1 - a2)
    den = L1 * (2 * M1 + M2 - M2 * math.cos(2 * a1 - 2 * a2))
    a1_a = (num1 + num2 + num3 * num4) / den

    num1 = 2 * math.sin(a1 - a2)
    num2 = (a1_v**2 * L1 * (M1 + M2))
    num3 = G * (M1 + M2) * math.cos(a1)
    num4 = a2_v**2 * L2 * M2 * math.cos(a1 - a2)
    den = L2 * (2 * M1 + M2 - M2 * math.cos(2 * a1 - 2 * a2))
    a2_a = (num1 * (num2 + num3 + num4)) / den

    # Update velocities & angles using dt and optional time scaling
    a1_v += a1_a * dt * TIME_SCALE
    a2_v += a2_a * dt * TIME_SCALE

    # apply light damping to keep system stable / slow down over time
    a1_v *= DAMPING
    a2_v *= DAMPING

    a1 += a1_v * dt * TIME_SCALE
    a2 += a2_v * dt * TIME_SCALE

    # --- Positions ---
    x1 = ORIGIN_X + L1 * math.sin(a1)
    y1 = ORIGIN_Y + L1 * math.cos(a1)

    x2 = x1 + L2 * math.sin(a2)
    y2 = y1 + L2 * math.cos(a2)

    # --- Draw pendulum with shadows and shading ---
    # shadow offsets
    sx_offset, sy_offset = 6, 6
    # draw rod 1 shadow
    pygame.draw.aaline(screen, (0, 0, 0, 80), (ORIGIN_X + sx_offset, ORIGIN_Y + sy_offset), (x1 + sx_offset, y1 + sy_offset))
    # draw rod 1
    pygame.draw.aaline(screen, (200, 200, 255), (ORIGIN_X, ORIGIN_Y), (x1, y1))
    # bob 1 shadow
    pygame.draw.circle(screen, (0, 0, 0, 100), (int(x1 + sx_offset), int(y1 + sy_offset)), M1 + 3)
    # bob 1 with radial-like shading
    pygame.draw.circle(screen, (180, 190, 255), (int(x1), int(y1)), M1 + 1)
    pygame.draw.circle(screen, (220, 225, 255), (int(x1 - M1//3), int(y1 - M1//3)), max(2, M1//2))

    # draw rod 2 shadow
    pygame.draw.aaline(screen, (0, 0, 0, 80), (x1 + sx_offset, y1 + sy_offset), (x2 + sx_offset, y2 + sy_offset))
    # draw rod 2
    pygame.draw.aaline(screen, (200, 255, 200), (x1, y1), (x2, y2))
    # bob 2 shadow
    pygame.draw.circle(screen, (0, 0, 0, 100), (int(x2 + sx_offset), int(y2 + sy_offset)), M2 + 3)
    # bob 2 with shading
    pygame.draw.circle(screen, (180, 255, 200), (int(x2), int(y2)), M2 + 1)
    pygame.draw.circle(screen, (235, 255, 230), (int(x2 - M2//3), int(y2 - M2//3)), max(2, M2//2))

    # --- Trail ---
    trail.append((x2, y2))
    if len(trail) > 1000:
        trail.pop(0)
    # draw to trail surface with alpha varying to create fading tail
    for i in range(1, len(trail)):
        age = len(trail) - i
        alpha = max(10, min(200, int(200 * (age / len(trail)))))
        color = (255, 120, 100, alpha)
        pygame.draw.line(trail_surf, color, trail[i-1], trail[i], 3)
    # blit trail surface onto main screen
    screen.blit(trail_surf, (0, 0))

    # overlay FPS and TIME_SCALE
    fps_text = font.render(f"FPS: {int(clock.get_fps())}", True, (220, 220, 220))
    speed_text = font.render(f"Speed: x{TIME_SCALE}", True, (220, 220, 220))
    screen.blit(fps_text, (10, 10))
    screen.blit(speed_text, (10, 30))

    pygame.display.flip()

pygame.quit()
