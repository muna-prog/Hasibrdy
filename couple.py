import pygame
import math, random
import numpy as np

WIDTH, HEIGHT = 540, 960
FPS = 60
TRACE_END = 8.0
FILL_END = 12.0
PINK = (255, 106, 169)
BLUE = (91, 140, 255)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("For Hasi 💖")
clock = pygame.time.Clock()

def ease_out(x):
    return 1 - (1 - x) ** 3

def blend(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def draw_moon(surf, p):
    color = blend(PINK, BLUE, p)
    pygame.draw.circle(surf, color, (450, 150), 52)
    # moon ka cut part - thora sa dark circle
    pygame.draw.circle(surf, (10, 10, 25), (474, 140), 46)

def draw_stars(surf, now):
    random.seed(42)
    for _ in range(80):
        x = random.randint(0, WIDTH)
        y = random.randint(0, 500)
        r = random.randint(1, 2)
        twinkle = abs(math.sin(now * 2 + x))
        alpha = int(100 + 155 * twinkle)
        pygame.draw.circle(surf, (255, 255, 255), (x, y), r)
    # glow wala text
    font = pygame.font.SysFont("Arial", 30, bold=True)
    txt = font.render("Hasi ❤️ Muna", True, blend(PINK, BLUE, min(now / 8, 1)))
    surf.blit(txt, (170, 850))

def draw_couple(surf, p):
    # p = 0 se 1 tak, trace progress
    # Boy
    boy_x, boy_y = 200, 650
    # Girl
    girl_x, girl_y = 330, 650
    color = blend(PINK, BLUE, p)

    # Agar trace poora nahi hua to sirf outline dikhao
    if p < 1:
        # sirf outline - circle head
        pygame.draw.circle(surf, color, (boy_x, 550), 35, 2)
        pygame.draw.circle(surf, color, (girl_x, 550), 35, 2)
        pygame.draw.line(surf, color, (boy_x, 585), (boy_x, 700), 2)
        pygame.draw.line(surf, color, (girl_x, 585), (girl_x, 700), 2)
    else:
        # Fill ho gaya - full couple
        pygame.draw.circle(surf, color, (boy_x, 550), 35)
        pygame.draw.circle(surf, color, (255, 200, 220), (girl_x, 550), 35)
        pygame.draw.line(surf, color, (boy_x, 585), (boy_x, 700), 12)
        pygame.draw.line(surf, (255, 180, 210), (girl_x, 585), (girl_x, 700), 12)
        # hath pakre hue
        pygame.draw.line(surf, (255, 255, 255), (boy_x + 10, 630), (girl_x - 10, 630), 4)
        # dil
        font = pygame.font.SysFont("Arial", 40)
        heart = font.render("❤️", True, (255, 80, 120))
        surf.blit(heart, (250, 580))

    # ground line - trace effect
    pygame.draw.line(surf, (80, 80, 120), (50, 720), (490, 720), 2)
    # progress bar
    pygame.draw.rect(surf, (40, 40, 60), (50, 750, 440, 10), border_radius=5)
    pygame.draw.rect(surf, color, (50, 750, int(440 * p), 10), border_radius=5)

start = pygame.time.get_ticks()
running = True
while running:
    ms = pygame.time.get_ticks() - start
    now = ms / 1000
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((5, 5, 20))
    p = ease_out(min(now / TRACE_END, 1))
    draw_moon(screen, p)
    draw_stars(screen, now)
    draw_couple(screen, p)
    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()