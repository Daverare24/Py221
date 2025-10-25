import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sprite Color Change Event")

# Clock for controlling frame rate
clock = pygame.time.Clock()

# Define custom event for color change
COLOR_CHANGE_EVENT = pygame.USEREVENT + 1
pygame.time.set_timer(COLOR_CHANGE_EVENT, 1000)  # Trigger every 1 second


# Define a simple Sprite class
class ColorSprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height, position):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.color = color
        self.image.fill(self.color)
        self.rect = self.image.get_rect(center=position)

    def change_color(self):
        """Change sprite color to a random color."""
        self.color = (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )
        self.image.fill(self.color)


# Create two sprites
sprite1 = ColorSprite((255, 0, 0), 100, 100, (200, 200))
sprite2 = ColorSprite((0, 0, 255), 100, 100, (400, 200))

# Add them to a group
all_sprites = pygame.sprite.Group(sprite1, sprite2)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Handle the custom color change event
        if event.type == COLOR_CHANGE_EVENT:
            for sprite in all_sprites:
                sprite.change_color()

    # Clear screen
    screen.fill((30, 30, 30))

    # Draw all sprites
    all_sprites.draw(screen)

    # Update display
    pygame.display.flip()

    # Cap the frame rate
    clock.tick(60)

pygame.quit()
