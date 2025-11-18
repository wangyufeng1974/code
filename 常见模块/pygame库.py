import pygame,sys

pygame.init()
screen = pygame.display.set_mode([640, 480])
screen.fill([255, 255, 255])
x = 50
x_speed = 5
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            sys.exit()
    pygame.draw.circle(screen, [255, 0, 0 ], [x + 30, 80], 30, 0)
    pygame.display.flip()
    pygame.time.delay(100)
    pygame.draw.rect(screen, [255, 255, 255], [x, 50, 60, 60], 0)
    x = x + x_speed
    if x > screen.get_width() - 60 or x < 0:
        x_speed = -x_speed
