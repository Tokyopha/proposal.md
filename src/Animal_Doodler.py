import pygame
from PIL import Image

pygame.init()

screen = pygame.display.set_mode((800,800))
pygame.display.set_caption("Animal Doolder")

def main():
    black = (0,0,0)
    white = (255, 255, 255)

    title_font = pygame.font.SysFont("comicsansms", 42)
    button_font = pygame.font.SysFont("comicsansms", 36)
    small_title_font = pygame.font.SysFont("comicsansms", 40)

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
    def draw_typewriter(text, font, y, elapsed, delay=0):

        speed = 50

        letters_shown = max(0, int((elapsed - delay) / speed))
        letters_shown = min(letters_shown, len(text))

        visible_text = text[:letters_shown]

        rendered_text = font.render(visible_text, True, white)

        screen.blit(
            rendered_text,
            (400 - rendered_text.get_width() // 2, y)
        )

        return letters_shown == len(text)

    def draw_fade_button(button, label, font, elapsed, delay,
                        button_color, text_color, radius=35):

        fade_duration = 250

        fade_amount = (elapsed - delay) / fade_duration
        fade_amount = max(0, min(1, fade_amount))

        alpha = int(255 * fade_amount)

        if alpha > 0:

            button_surface = pygame.Surface(
                button.size, pygame.SRCALPHA
            )

            pygame.draw.rect(
                button_surface,
                (*button_color, alpha),
                button_surface.get_rect(),
                border_radius=radius
            )

            text = font.render(label, True, text_color)
            text.set_alpha(alpha)

            button_surface.blit(
                text,
                (
                    button.centerx - button.x - text.get_width() // 2,
                    button.centery - button.y - text.get_height() // 2
                )
            )

            screen.blit(button_surface, button.topleft)

        return fade_amount >= 1

    gif_durations =  []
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

    selected_color = None

    clock = pygame.time.Clock()

    screen_animation_timer = 0
    previous_game_state = game_state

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
                        if screen_animation_timer >= 3430 and button.collidepoint(event.pos):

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

        if game_state != previous_game_state:
            screen_animation_timer = 0
            previous_game_state = game_state

        screen_animation_timer += clock.get_time()

        screen.fill((black))
        pygame.draw.rect(screen, white, (40, 30, 720, 740), 3)

        if game_state == "animal":
            draw_typewriter("Hello Friend!", title_font, 180, screen_animation_timer)
            draw_typewriter(
                "What would you like to doodle?", title_font, 240,
                screen_animation_timer, delay = 700
            )

            for animal, button in animal_buttons.items():
                draw_fade_button(
                    button,
                    animal,
                    button_font,
                    screen_animation_timer,
                    1500 + (list(animal_buttons).index(animal) * 180),
                    white,
                    black
                )
        elif game_state == "accessories":

            draw_typewriter(
                f"Any accessories for your {selected_animal.lower()}?", title_font,
                240, screen_animation_timer
            )

            for i, (accessory, button) in enumerate(accessory_buttons.items()):

                if accessory in selected_accessories:
                    button_color = (150, 200, 150)
                else:
                    button_color = white

                draw_fade_button(
                    button,
                    accessory,
                    button_font,
                    screen_animation_timer,
                    1800 + (i * 180),
                    button_color,
                    black
                )
            draw_fade_button(
                continue_button,
                "Continue",
                button_font,
                screen_animation_timer,
                1800 + (len(accessory_buttons) * 180),
                white,
                black,
                radius = 25
            )

        elif game_state =="color":

            draw_typewriter (f"What color would you like your {selected_animal.lower()}?",
                            small_title_font, 260,
                            screen_animation_timer
                            )
            
            for i, (color, button) in enumerate(color_buttons.items()):

                if color == "White":
                    text_color = black
                elif color == "Yellow":
                    text_color = (200, 150, 0)
                else:
                    text_color = animal_colors[color]

                draw_fade_button(
                    button,
                    color,
                    button_font,
                    screen_animation_timer,
                    2100 + (i * 180),
                    white,
                    text_color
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
if __name__ == "__main__":
    main()