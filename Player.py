import pygame
import os

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        
        # Configuración de tamaño de cada frame
        self.frame_width = 96
        self.frame_height = 84
        self.scale = 1  # Escala inicial
        self.display_width = self.frame_width * self.scale
        self.display_height = self.frame_height * self.scale
        
        # Cargar sprites de cada animación
        self.load_animation_sprites()
        
        # Configuración inicial
        self.image = self.idle_frames[0]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # Variables de movimiento
        self.velocity_x = 0
        self.velocity_y = 0
        self.speed = 5
        self.jump_power = -15
        self.gravity = 0.8
        self.on_ground = False
        
        # Animación
        self.current_frame = 0
        self.animation_cooldown = 60  # ms entre frames
        self.last_update = pygame.time.get_ticks()
        self.facing_right = True
        
        # Número de frames por animación
        self.idle_frames_count = 7
        self.jump_frames_count = 5
        self.run_frames_count = 8
    
    def load_animation_sprites(self):
        # Cargar frames de IDLE
        self.idle_frames = self.load_frames('assets/sprites/IDLE.png', 7)
        
        # Cargar frames de JUMP
        self.jump_frames = self.load_frames('assets/sprites/JUMP.png', 5)
        
        # Cargar frames de RUN
        self.run_frames = self.load_frames('assets/sprites/RUN.png', 8)
    
    def load_frames(self, filename, frame_count):
        frames = []
        try:
            # Cargar la imagen completa
            sprite_sheet = pygame.image.load(filename).convert_alpha()
            
            # Extraer cada frame individual
            for i in range(frame_count):
                # Crear una superficie para el frame
                frame = pygame.Surface((self.frame_width, self.frame_height), pygame.SRCALPHA)
                
                # Calcular posición X del frame
                frame_x = i * self.frame_width
                
                # Recortar el frame de la imagen completa
                frame.blit(sprite_sheet, (0, 0), (frame_x, 0, self.frame_width, self.frame_height))
                
                # Escalar si es necesario
                if self.scale != 1:
                    frame = pygame.transform.scale(frame, (self.display_width, self.display_height))
                
                frames.append(frame)
                
        except Exception as e:
            print(f"Error cargando {filename}: {e}")
            # Crear frames de colores como fallback
            for i in range(frame_count):
                color_val = 255 - (i * 20)
                frame = pygame.Surface((self.display_width, self.display_height), pygame.SRCALPHA)
                if "IDLE" in filename:
                    frame.fill((color_val, 0, 0, 255))  # Rojo para idle
                elif "JUMP" in filename:
                    frame.fill((0, 0, color_val, 255))  # Azul para jump
                elif "RUN" in filename:
                    frame.fill((0, color_val, 0, 255))  # Verde para run
                frames.append(frame)
        
        return frames
    
    def update(self, platforms):
        # Aplicar gravedad
        self.velocity_y += self.gravity
        
        # Movimiento horizontal
        self.rect.x += self.velocity_x
        
        # Movimiento vertical
        self.rect.y += self.velocity_y
        self.on_ground = False
        
        # Limitar dentro de la pantalla (suelo virtual)
        if self.rect.bottom > 500:
            self.rect.bottom = 500
            self.on_ground = True
            self.velocity_y = 0
        
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > 800:
            self.rect.right = 800
        
        # Actualizar animación
        self.animate()
    
    def move(self, dx, dy):
        self.velocity_x = dx * self.speed
        if dx < 0:
            self.facing_right = False
        elif dx > 0:
            self.facing_right = True
    
    def jump(self):
        if self.on_ground:
            self.velocity_y = self.jump_power
            self.on_ground = False
    
    def animate(self):
        current_time = pygame.time.get_ticks()
        
        if current_time - self.last_update >= self.animation_cooldown:
            self.last_update = current_time
            
            # Determinar qué animación usar
            if not self.on_ground:
                # Animación de salto
                self.current_frame = (self.current_frame + 1) % self.jump_frames_count
                frame = self.jump_frames[self.current_frame]
            elif self.velocity_x != 0:
                # Animación de correr
                self.current_frame = (self.current_frame + 1) % self.run_frames_count
                frame = self.run_frames[self.current_frame]
            else:
                # Animación de idle
                self.current_frame = (self.current_frame + 1) % self.idle_frames_count
                frame = self.idle_frames[self.current_frame]
            
            # Aplicar volteo si va hacia la izquierda
            if not self.facing_right:
                self.image = pygame.transform.flip(frame, True, False)
            else:
                self.image = frame
    
    def set_sprite_scale(self, scale):
        """Cambiar la escala de los sprites"""
        self.scale = scale
        self.display_width = self.frame_width * self.scale
        self.display_height = self.frame_height * self.scale
        
        # Recargar todos los frames con la nueva escala
        self.load_animation_sprites()
        
        # Actualizar rectángulo de colisión
        old_center = self.rect.center
        self.rect = self.image.get_rect()
        self.rect.center = old_center