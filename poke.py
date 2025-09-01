import pygame
import random
import requests
import io

# Inicializar Pygame
pygame.init()

# Dimensiones de la ventana
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Captura Pokémon")

# Función para cargar imágenes desde una URL (formato compatible como PNG)
def load_image_from_url(url, size):
    response = requests.get(url)
    image_file = io.BytesIO(response.content)
    img = pygame.image.load(image_file).convert_alpha()
    return pygame.transform.scale(img, size)

# Cargar imágenes válidas (formato PNG)
poke_ball_img = load_image_from_url(
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/items/poke-ball.png", (50, 50))

pikachu_img = load_image_from_url(
    "https://img.pokemondb.net/sprites/home/normal/pikachu.png", (100, 100))

# Posiciones iniciales
pokemon_x = 100
pokemon_y = 250

ball_x = 700
ball_y = 250

# Velocidad del Pokémon
pokemon_speed = 2

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fuente
font = pygame.font.SysFont("Arial", 36)

# Variables de estado
captured = False
running = True

# Bucle principal del juego
while running:
    pygame.time.delay(30)
    win.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not captured:
        # Movimiento del Pokémon hacia la Pokébola
        if pokemon_x < ball_x:
            pokemon_x += pokemon_speed

        # Verificar colisión
        if abs(pokemon_x - ball_x) < 50 and abs(pokemon_y - ball_y) < 50:
            captured = True

    # Dibujar Pokébola y Pokémon
    if not captured:
        win.blit(pikachu_img, (pokemon_x, pokemon_y))
    else:
        # Mostrar mensaje de captura
        text = font.render("¡Pikachu fue capturado!", True, BLACK)
        win.blit(text, (250, 250))

    win.blit(poke_ball_img, (ball_x, ball_y))

    pygame.display.update()

pygame.quit()
