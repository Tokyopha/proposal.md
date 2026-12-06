import pygame

pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Animal Doolder")


black = (0,0,0)
white = (255, 255, 255)

title_font = pygame.font.SysFont("comicsansms", 42)
button_font = pygame.font.SysFont("comicsansms", 36)

game_state = "animal"

animal_buttons = {
    "Cat": pygame.Rect(100, 390, 260, 120),
    "Dog": pygame.Rect(440, 390, 260, 120),
    "Bunny": pygame.Rect(100, 550, 260, 120)
}

selected_animal = None
 
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if event.type == pygame.MOUSEBUTTONDOWN:
        if game_state == "animal":
            for animal, button in animal_buttons.items():
                if button.collidepoint(event.pos):
                    selected_animal = animal
                    game_state = "accessories"

    screen.fill((black))


    pygame.draw.rect(screen, white, (40, 30, 720, 740), 3)

    pygame.display.flip()
pygame.quit()