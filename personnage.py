import pygame
from projectile import Projectile

class Personnage(pygame.sprite.Sprite):
    
    def __init__(self, game):
        super().__init__()
        self.game = game
        self.health = 100
        self.max_health = 100
        self.attack = 10
        self.velocity = 0.7
        self.all_projectiles = pygame.sprite.Group()
        self.image = pygame.image.load('images/Ninjagentil.png')
        self.image = pygame.transform.scale(self.image, (70, 50))
        self.rect = self.image.get_rect()
        self.rect.x = 200
        self.rect.y = 620
        self.x = float(self.rect.x)
        
    def launch_projectile(self):
        self.all_projectiles.add(Projectile(self))
    
    def move_right(self):
        # si pas de collision
        if not self.game.check_collision(self, self.game.all_ennemies):
            self.x += self.velocity
            self.rect.x = int(self.x)
        
    
    def move_left(self):
        self.x -= self.velocity
        self.rect.x = int(self.x)
        
        
        