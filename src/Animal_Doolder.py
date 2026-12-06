import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Animal Doolder")


black = (0,0,0)
white = (255, 255, 255)

title_font = pygame.font.SysFont("comicsansms", 42)
button_font = pygame.font.SysFont("comicsansms", 36)

game_state = "animal"
 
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
    screen.blit(text,(button.centerx - text.get_width() // 2,
                      button.centery - text.get_height() // 2))

    pygame.display.flip()
pygame.quit()