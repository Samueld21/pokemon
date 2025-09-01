import pygame
import random
import requests
import io
import math

# Inicializar Pygame
pygame.init()

# Dimensiones de la ventana
WIDTH, HEIGHT = 800, 600
win = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Captura Pokémon")

# Función para cargar imágenes desde una URL
def load_image_from_url(url, size):
    response = requests.get(url)
    image_file = io.BytesIO(response.content)
    img = pygame.image.load(image_file).convert_alpha()
    return pygame.transform.scale(img, size)

# Cargar imágenes válidas
poke_ball_img = load_image_from_url(
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/items/poke-ball.png", (30, 30))

pikachu_img = load_image_from_url(
    "https://img.pokemondb.net/sprites/home/normal/pikachu.png", (100, 100))

# Posiciones iniciales
pokemon_x = 400
pokemon_y = 250

# Dirección aleatoria inicial
pokemon_dx = random.choice([-1, 1]) * 2
pokemon_dy = random.choice([-1, 1]) * 2

# Colores
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

# Fuente
font = pygame.font.SysFont("Arial", 36)

# Lista de pokeballs
pokeballs = []

# Estado de captura
captured = False
running = True

# Clase para Pokébolas lanzadas
class Pokeball:
    def __init__(self, x, y, target_x, target_y):
        self.x = x
        self.y = y
        self.speed = 7

        # Calcular dirección hacia el objetivo
        dx = target_x - x
        dy = target_y - y
        distance = math.hypot(dx, dy)
        self.vel_x = dx / distance * self.speed
        self.vel_y = dy / distance * self.speed

    def move(self):
        self.x += self.vel_x
        self.y += self.vel_y

    def draw(self, surface):
        surface.blit(poke_ball_img, (int(self.x), int(self.y)))

# Bucle principal
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    win.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Lanzar Pokébola con clic
        if event.type == pygame.MOUSEBUTTONDOWN and not captured:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            pokeballs.append(Pokeball(50, HEIGHT // 2, mouse_x, mouse_y))

    if not captured:
        # Movimiento errático de Pikachu
        pokemon_x += pokemon_dx
        pokemon_y += pokemon_dy

        # Rebote en los bordes
        if pokemon_x < 0 or pokemon_x > WIDTH - 100:
            pokemon_dx *= -1
        if pokemon_y < 0 or pokemon_y > HEIGHT - 100:
            pokemon_dy *= -1

        # Mover Pokébolas
        for ball in pokeballs:
            ball.move()

        # Verificar colisión
        for ball in pokeballs:
            if abs(ball.x - pokemon_x) < 50 and abs(ball.y - pokemon_y) < 50:
                captured = True
                break

    # Dibujar elementos
    if not captured:
        win.blit(pikachu_img, (pokemon_x, pokemon_y))
    else:
        text = font.render("¡Pikachu fue capturado!", True, BLACK)
        win.blit(text, (250, 250))

    for ball in pokeballs:
        ball.draw(win)

    pygame.display.update()

pygame.quit()
