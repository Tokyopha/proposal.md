import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Animal Doolder")
button = pygame.Rect(300, 350, 200, 75)
button_color = (100, 150, 200)

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if event.type == pygame.MOUSEBUTTONDOWN:
        if button.collidepoint(event.pos):
            print("Button clicked")
            
    screen.fill((30,30,30))
    pygame.draw.rect(screen, button_color,button)

    pygame.display.flip()
pygame.quit()