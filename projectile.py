import pygame

class Projectile(pygame.sprite.Sprite):
    
    def __init__(self):
        super().__init__()
        self.velocity = 10
        self.image = pygame.image.load('star.png')
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()
        self.attack = 10
        self.velocity = 3
        
    