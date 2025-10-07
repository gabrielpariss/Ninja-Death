import pygame
from game import Game


pygame.init()


pygame.display.set_caption("Ninja Death")
screen = pygame.display.set_mode((1080,720))


background = pygame.image.load('back.jpg')
background = pygame.transform.scale(background, (1080, 720))

game = Game()


running = True

while running:
    
    screen.blit(background, (0,0))
    screen.blit(game.personnage.image, game.personnage.rect)
    
    #appliquer les images projectiles
    game.personnage.all_projectiles.draw(screen)
    
    if game.pressed.get(pygame.K_RIGHT) and game.personnage.rect.x + game.personnage.rect.width< screen.get_width():
        game.personnage.move_right()
    elif game.pressed.get(pygame.K_LEFT) and game.personnage.rect.x > 0:
        game.personnage.move_left()
        
    
    # mettre à jour l'écran
    pygame.display.flip()
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
            print("Fermeture du jeu")
            
        elif event.type == pygame.KEYDOWN:
            game.pressed[event.key] = True
            # detecter si la touche a est activée pour lancer un projectile
            if event.key == pygame.K_a:
                game.personnage.launch_projectile()
        elif event.type == pygame.KEYUP:
            game.pressed[event.key] = False
                
        
            
            




