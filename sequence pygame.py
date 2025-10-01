import pygame as py
from sys import exit

# ------------------------------
# Button Class
# ------------------------------
class Button:
    def __init__(self, text, font, color, pos):
        self.image = font.render(text, True, color).convert()
        self.rect = self.image.get_rect(center=pos)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)


# ------------------------------
# Game Class
# ------------------------------
class Game:
    def __init__(self):
        py.init()
        self.screen = py.display.set_mode((1020, 600))
        py.display.set_caption("Sequence Game")
        self.clock = py.time.Clock()

        # Fonts
        self.font = py.font.Font(None, 50)

        # Backgrounds
        self.main_bg = py.Surface((1020, 600))
        self.main_bg.fill("Black")
        self.game_bg = py.Surface((1020, 600))
        self.game_bg.fill("Gray")

        # Logo
        self.logo = py.image.load("C:/Sequence game DT project/Graphics Assets/Logo/Logo.jpg").convert_alpha()
        self.logo_rect = self.logo.get_rect(center=(510, 300))

        # Text Buttons
        self.play_button = Button("Play", self.font, "Blue", (510, 400))
        self.back_button = Button("Return", self.font, "Black", (60, 30))
        self.welcome_text = self.font.render("Welcome to Sequence", True, "Green")
        self.welcome_rect = self.welcome_text.get_rect(center=(510, 100))

        # Game state
        self.state = "MAIN_MENU"  # MAIN_MENU or GAME

    # --------------------------
    # Main Loop
    # --------------------------
    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(60)

    # --------------------------
    # Handle Events
    # --------------------------
    def handle_events(self):
        for event in py.event.get():
            if event.type == py.QUIT:
                py.quit()
                exit()

            if event.type == py.MOUSEBUTTONDOWN:
                mouse = py.mouse.get_pos()
                self.handle_mouse_click(mouse)

    def handle_mouse_click(self, mouse):
        if self.state == "MAIN_MENU":
            if self.play_button.is_clicked(mouse):
                self.state = "GAME"

        elif self.state == "GAME":
            if self.back_button.is_clicked(mouse):
                self.state = "MAIN_MENU"

    # --------------------------
    # Update Game Logic
    # --------------------------
    def update(self):
        pass  # placeholder (future updates like cards)

    # --------------------------
    # Draw Screens
    # --------------------------
    def draw(self):
        if self.state == "MAIN_MENU":
            self.screen.blit(self.main_bg, (0, 0))
            self.screen.blit(self.logo, self.logo_rect)
            self.play_button.draw(self.screen)

        elif self.state == "GAME":
            self.screen.blit(self.game_bg, (0, 0))
            self.screen.blit(self.welcome_text, self.welcome_rect)
            self.back_button.draw(self.screen)

        py.display.update()


# ------------------------------
# Run Game
# ------------------------------
if __name__ == "__main__":
    game = Game()
    game.run()
