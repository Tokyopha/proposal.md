import pygame
from PIL import Image

pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Animal Doolder")


black = (0,0,0)
white = (255, 255, 255)

title_font = pygame.font.SysFont("comicsansms", 42)
button_font = pygame.font.SysFont("comicsansms", 36)

def load_gif(filename):

    gif = Image.open(filename)

    frames = []
    duration = []

    for frame in range(gif.n_frames):
        gif.seek(frame)

        frame_image = gif.convert("RGBA")
        frame_image = frame_image.resize((640, 660))

        frame_surface = pygame.image.frombytes(
            frame_image.tobytes(),
            frame_image.size,
            "RGBA"
        )

        frames.append(frame_surface)
        duration.append(gif.info.get("duration", 100))

    return frames, duration

gif = Image.open("animals/cat/cat_bow.gif")

orginal_gif_frames = []
gif_durations =  []

for frame in range(gif.n_frames):
    gif.seek(frame)

    frame_image = gif.convert("RGBA")
    frame_image = frame_image.resize((640, 660))

    orginal_gif_frames.append(frame_image.copy())
    gif_durations.append(gif.info.get("duration", 100))

gif_frames = []
gif_durations = []
gif_index = 0
gif_timer = 0
gif_finished = False

def recolor_gif(color):

    colored_frames = []

    for frame_image in orginal_gif_frames:
        pixels = []
        for r, g, b, a in frame_image.getdata():
            if a== 0:
                pixels.append((0, 0, 0, 0))
            else:
                pixels.append((color[0], color[1], color[2], a))

        recolored_image = Image.new("RGBA", frame_image.size)
        recolored_image.putdata(pixels)

        frame_surface = pygame.image.frombytes(
            recolored_image.tobytes(),
            recolored_image.size,
            "RGBA"
        )

        colored_frames.append(frame_surface)
    return colored_frames

game_state = "animal"

animal_buttons = {
    "Cat": pygame.Rect(100, 390, 260, 120),
    "Dog": pygame.Rect(440, 390, 260, 120),
    "Bunny": pygame.Rect(100, 550, 260, 120),
    "Fish": pygame.Rect(440, 550, 260, 120)
}

selected_animal = None

accessory_buttons = {
    "Bow": pygame.Rect(100, 390, 260, 120),
    "Hat": pygame.Rect(440, 390, 260, 120),
    "Sweater": pygame.Rect(100, 550, 260, 120),
    "Collar": pygame.Rect(440, 550, 260, 120)
}

selected_accessories = []

continue_button = pygame.Rect(310, 700, 180, 50)

color_buttons = {
    "White": pygame.Rect(150, 370, 210, 80),
    "Red": pygame.Rect(440, 370, 210, 80),
    "Yellow": pygame.Rect(150, 480, 210, 80),
    "Blue": pygame.Rect(440, 480, 210, 80),
    "Green": pygame.Rect(150, 590, 210, 80),
    "Purple": pygame.Rect(440, 590, 210, 80)
}

animal_colors = {
    "White": (255, 255, 255),
    "Red": (255, 0, 0),
    "Yellow": (255, 255, 0),
    "Blue": (0, 100, 255),
    "Green": (0, 200, 0),
    "Purple": (160, 50, 200)
}

gif_frames_by_color = {}

selected_color = None

clock = pygame.time.Clock()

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

            elif game_state == "accessories":

                if continue_button.collidepoint(event.pos):
                    game_state = "color"
                for accessory, button in accessory_buttons.items():
                    if button.collidepoint(event.pos):

                        if accessory in selected_accessories:
                            selected_accessories.remove(accessory)

                        else:
                            if accessory == "Bow" and "Hat" in selected_accessories:
                                selected_accessories.remove("Hat")
                            elif accessory == "Hat" and "Bow" in selected_accessories:
                                selected_accessories.remove("Bow")

                            selected_accessories.append(accessory)
            elif game_state == "color":
                for color, button in color_buttons.items():
                    if button.collidepoint(event.pos):

                        selected_color = color

                        animal_name = selected_animal.lower()

                        accessory_order = ["bow","hat","sweater","collar"]
                    
                        selected_acessory_names = [
                        accessory.lower() for accessory in selected_accessories
                        ]
                    
                        accessory_name = "_".join(
                            accessory for accessory in accessory_order
                            if accessory in selected_acessory_names
                        )

                        if accessory_name:
                            gif_name = f"{animal_name}_{accessory_name}_{color.lower()}.gif"
                        else:
                            gif_name = f"{animal_name}_{color.lower()}.gif"

                        gif_path = f"animals/{animal_name}/colored/{gif_name}"

                        gif_frames, gif_durations = load_gif(gif_path)

                        gif_index = 0
                        gif_timer = 0
                        gif_finished = False

                        game_state = "drawing"

            elif game_state == "drawing":
                selected_animal = None
                selected_accessories = []
                selected_color = None

                gif_index = 0
                gif_timer = 0
                gif_finished = False

                game_state = "animal"

    screen.fill((black))
    pygame.draw.rect(screen, white, (40, 30, 720, 740), 3)

    if game_state == "animal":
        title = title_font.render("Hello Friend!", True, white)
        screen.blit(title,(400 - title.get_width() // 2, 100))

        subtitle = title_font.render(
            "What would you like to doodle?", True, white
        )
        screen.blit(subtitle, (400 - subtitle.get_width() // 2, 200))

        for animal, button in animal_buttons.items():
            pygame.draw.rect(
                screen, white, button, border_radius = 35
            )

            text = button_font.render(animal, True, black)

            screen.blit(
                text,
                (button.centerx - text.get_width() // 2,
                 button.centery - text.get_height() // 2)
            )
    elif game_state == "accessories":

        message = title_font.render(
            f"Any accessories for your {selected_animal}?", True, white
        )

        screen.blit(
            message,
            (400 - message.get_width() // 2, 300)
        )

        for accessory, button in accessory_buttons.items():

            if accessory in selected_accessories:
                button_color = (150, 200, 150)
            else:
                button_color = white

            pygame.draw.rect(
                screen, button_color, button, border_radius = 35
            )

            text = button_font.render(accessory, True, black)

            screen.blit(
                text,
                (button.centerx - text.get_width() // 2,
                 button.centery - text.get_height() // 2)
            )
        pygame.draw.rect(
            screen, white, continue_button, border_radius = 25
        )

        continue_text = pygame.font.SysFont("comicsansms", 26).render ("Continue", True, black)
        screen.blit(
            continue_text,
            (continue_button.centerx - continue_text.get_width() //2,
             continue_button.centery - continue_text.get_height() // 2)
            )
    elif game_state =="color":

        message = title_font.render(
            f"What color would you like your {selected_animal}?",
            True, white
        )
        screen.blit(
            message,
            (400 - message.get_width() //2, 300)
        )

        for color, button in color_buttons.items():

            pygame.draw.rect(
                screen, white, button, border_radius = 35
            )

            if color == "White":
                text_color = black
            else:
                text_color = animal_colors[color]

            text = button_font.render(color, True, text_color) 

            screen.blit(
                text,
                (button.centerx - text.get_width() // 2,
                button.centery - text.get_height() // 2)
            )
    elif game_state == "drawing":
        if not gif_finished:
            gif_timer += clock.get_time()

            if gif_timer >= gif_durations[gif_index]:
                gif_timer = 0

                if gif_index < len(gif_frames) - 1:
                    gif_index += 1
                else:
                    gif_finished = True
        screen.blit(gif_frames[gif_index], (80,70))

    clock.tick(60)

    pygame.display.flip()

pygame.quit()