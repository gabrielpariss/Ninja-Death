import pygame
from personnage import Personnage
from ennemie import Ennemie

class Game:
    def __init__(self):
        self.all_personnages = pygame.sprite.Group()
        self.personnage = Personnage(self)
        self.all_personnages.add(self.personnage)
        # groupe d'ennemie
        self.all_ennemies = pygame.sprite.Group()
        self.pressed = {}
        self.spawn_ennemie()
        
    def check_collision(self, sprite, group):
        return pygame.sprite.spritecollide(sprite, group, False, pygame.sprite.collide_mask)
            
    def spawn_ennemie(self):
        ennemie = Ennemie(self)
        self.all_ennemies.add(ennemie)
