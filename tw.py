import pygame,random
pygame.init()
color=["black","blue","orange"]
bg_colors=["white","red","yellow"]
wd=pygame.display.set_mode((200,300))
clock=pygame.time.Clock()
bg="blue"
class sprite(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image=pygame.Surface((50,60))
        self.image.fill("white")
        self.rect=self.image.get_rect(center=(random.randint(30,170),random.randint(20,270)))
        self.dx=random.choice([-2,2])
        self.dy=random.choice([-2,2])
    def update(self):
        global bg
        self.rect.x += self.dx
        self.rect.y += self.dy
        if self.rect.left<=0 or self.rect.right>=200:
            self.dx=-self.dx
            self.image.fill(random.choice(color))
            bg=random.choice(bg_colors)
        if self.rect.top<=0 or self.rect.bottom>=300:
            self.dy=-self.dy
            self.image.fill(random.choice(color))
            bg=random.choice(bg_colors)
ob1=sprite()
running=True
while running:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
    ob1.update()
    wd.fill(bg)
    wd.blit(ob1.image,ob1.rect)
    pygame.display.flip()
    clock.tick(120)
pygame.quit()
