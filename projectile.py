import pygame

class Projectile(pygame.sprite.Sprite):
    
    def __init__(self, personnage):
        super().__init__()
        self.velocity = 10
        self.personnage = personnage
        self.image = pygame.image.load('images/star.png')
        self.image = pygame.transform.scale(self.image, (30, 30))
        self.rect = self.image.get_rect()
        self.rect.x = personnage.rect.x + 80
        self.rect.y = personnage.rect.y
        self.velocity = 1.2
        self.origin_image = self.image
        self.angle = 0
        
    def rotate(self):
        self.angle += 10
        self.image = pygame.transform.rotozoom(self.origin_image, self.angle, 1)
        self.rect = self.image.get_rect(center=self.rect.center)
        
        
    def remove(self):
        self.personnage.all_projectiles.remove(self)
        
        
    def move(self):
        self.rect.x += self.velocity
        self.rotate()
        # collision mosntre
        for ennemie in self.personnage.game.check_collision(self, self.personnage.game.all_ennemies):
            self.remove()
            # infliger des dégâts
            ennemie.damage(self.personnage.attack)
        #verifier pas présent écran
        if self.rect.x > 1080:
            self.remove()
            
        
    
    
    