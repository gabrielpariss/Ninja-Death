import pygame

class Ennemie(pygame.sprite.Sprite):
    
    def __init__(self, game):
        super().__init__()
        self.game = game
        self.health = 20
        self.max_health = 20
        self.attack = 5
        self.image = pygame.image.load("images/ninjamechant.png")
        self.image = pygame.transform.scale(self.image, (70, 50))
        self.rect = self.image.get_rect()
        self.rect.x = 750
        self.rect.y = 620
        self.velocity = 0.1
        self.x = float(self.rect.x)
        
    def damage(self, amount):
        self.health -= amount
        
        #vérifier si health <= 0
        if self.health <= 0:
            self.rect.x = 750
            self.health = self.max_health
        
    def update_health_bar(self, surface):
        bar_color = (255, 0, 0)
        back_bar_color = (60, 63, 60)
        
        bar_position = [self.rect.x + 20, self.rect.y - 10, self.health, 5]
        back_bar_position = [self.rect.x + 20, self.rect.y - 10, self.max_health, 5]
        
        pygame.draw.rect(surface, back_bar_color, back_bar_position)
        pygame.draw.rect(surface, bar_color, bar_position)
        
        
        
    def forward(self):
        # déplacement seulement si pas de collision
        if not self.game.check_collision(self, self.game.all_personnages):
            self.x -= self.velocity      
            self.rect.x = int(self.x)
            
            
        



