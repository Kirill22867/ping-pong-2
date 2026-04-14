import pygame

class Sprite():
    def __init__(self,center,img):
        self.img = img
        self.rect = img.get_frect(center=center)
    def render(self):
        s.blit(self.img,self.rect)

class Player(Sprite):
    def __init__(self,center,img,btnup,btndw,speed):
        super().__init__(center,img)
        self.btnup = btnup
        self.btndw = btndw
        self.speed = speed
    
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[self.btnup] == True:
            self.rect.y -= self.speed
        if keys[self.btndw] == True:
            self.rect.y += self.speed

        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > 600:
            self.rect.bottom = 600

w = pygame.Window('ping pong',[800,600])
c = pygame.Clock()
s = w.get_surface()

i_player = pygame.image.load('rocket.png').convert_alpha()
i_player = pygame.transform.scale(i_player,[20,100])

i_bg = pygame.image.load('background.png').convert_alpha()
i_bg = pygame.transform.scale(i_bg,[800,600])

player1 = Player([20,300],i_player,pygame.K_w,pygame.K_s,3)
player2 = Player([780,300],i_player,pygame.K_UP,pygame.K_DOWN,3)

run = True
while run:
    for event in pygame.event.get():
        if event.type == pygame.WINDOWCLOSE:
            run = False

    s.fill('white')
    s.blit(i_bg)

    player1.render()
    player1.update()
    player2.render()
    player2.update()

    w.flip()
    c.tick(60)
    