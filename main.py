import pygame
import sys
from Player import Player

class Game:
    def __init__(self):
        pygame.init()
        
        # Configuración de la pantalla
        self.WIDTH, self.HEIGHT = 800, 600
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Animaciones Separadas - IDLE, JUMP, RUN")
        
        # Reloj para controlar FPS
        self.clock = pygame.time.Clock()
        self.FPS = 60
        
        # Crear jugador
        self.player = Player(100, 300)
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)
        
        # Variables del juego
        self.running = True
        self.bg_color = (50, 50, 50)
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(self.FPS)
        
        pygame.quit()
        sys.exit()
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            if event.type == pygame.KEYDOWN:
                # Cambiar escala
                if event.key == pygame.K_1:
                    self.player.set_sprite_scale(0.5)
                elif event.key == pygame.K_2:
                    self.player.set_sprite_scale(1.0)
                elif event.key == pygame.K_3:
                    self.player.set_sprite_scale(1.5)

        # Y modifica el método update para salto constante:
    def update(self):
        keys = pygame.key.get_pressed()
        dx = 0
    
        # Movimiento horizontal
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx = -1
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx = 1
    
        # Salto con ESPACIO o W (mantener presionado)
        if (keys[pygame.K_SPACE] or keys[pygame.K_w]) and self.player.on_ground:
            self.player.jump()
    
        self.player.move(dx, 0)
        self.player.update([])
    
    def draw(self):
        self.screen.fill(self.bg_color)
        self.all_sprites.draw(self.screen)
        
        # Dibujar información detallada
        font = pygame.font.Font(None, 24)
        info = [
            "CONTROLES:",
            "Flechas Izq/Der o A/D: Moverse",
            "Espacio: Saltar",
            "1/2/3: Cambiar escala (0.5x, 1x, 1.5x)",
            "",
            "ESTADO ACTUAL:",
            f"Velocidad X: {self.player.velocity_x}",
            f"En suelo: {self.player.on_ground}",
            f"Frame actual: {self.player.current_frame}",
            f"Escala: {self.player.scale}x"
        ]
        
        for i, text in enumerate(info):
            text_surface = font.render(text, True, (255, 255, 255))
            self.screen.blit(text_surface, (10, 10 + i * 25))
        
        pygame.display.flip()

if __name__ == "__main__":
    game = Game()
    game.run()