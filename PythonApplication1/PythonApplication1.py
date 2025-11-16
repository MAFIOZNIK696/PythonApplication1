import pygameh

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# список точек следа
trail = []

def glow_circle(surface, pos, radius, color):
    for i in range(radius, 0, -1):
        alpha = 255 * (i / radius) ** 2
        glow = pygame.Surface((radius*2, radius*2), pygame.SRCALPHA)
        pygame.draw.circle(glow, (*color, int(alpha)), (radius, radius), i)
        surface.blit(glow, (pos[0] - radius, pos[1] - radius))


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill((10, 10, 20))

    # позиция мыши
    mouse_pos = pygame.mouse.get_pos()
    trail.append(mouse_pos)

    # ограничиваем длину следа
    if len(trail) > 40:
        trail.pop(0)

    # рисуем светящиеся круги
    for i, pos in enumerate(trail):
        glow_circle(screen, pos, 30, (150, 80, 255))

    pygame.display.flip()
    clock.tick(60)
