import pygame

class Area():
    def __init__(self, color, width, height, x, y):
        self.color = color
        self.rect = pygame.Rect(x, y, width, height)
    
    def draw(self):
        pygame.draw.rect(display, self.color, self.rect)
    
    def collide(self, rect):
        return self.rect.colliderect(rect)

class Picture(Area):
    def __init__(self, picture, width, height, x, y):
        super().__init__(None, width, height, x, y)
        self.image = pygame.image.load(picture)
    
    def draw(self):
        display.blit(self.image, (self.rect.x, self.rect.y))

pygame.init()

display = pygame.display.set_mode((500, 500))
purple = (50, 0, 100)
display.fill(purple)

platform = Picture('platform.png', 50, 10, 20, 450)
platform.draw()

ball = Picture('ball.png', 30, 30, 20, 390)
ball.draw()


enemies = []
x = 0
y = 0
n = 0
for i in range(3):
    for i in range(9 - n):
        monster = Picture('enemy.png', 30, 30, 20 + x, 20 + y)
        enemies.append(monster)
        x += 55
    y += 55
    n += 1
    x = 22.5 * n
    
clock = pygame.time.Clock()

left = False
right = False

speed_x = 2
speed_y = 2

game_over = False
finish_win = 'You are winner'
finish_lose = 'You are looser'
finish = pygame.font.SysFont('verdana', 50)

while not game_over:
    display.fill(purple)
    for enemy in enemies:
        enemy.draw()

        if enemy.rect.colliderect(ball.rect):
            enemies.remove(enemy)
            speed_y *= -1
    

    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_a:
                left = True
            elif event.key == pygame.K_d:
                right = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_a:
                left = False
            elif event.key == pygame.K_d:
                right = False

    if left:
        platform.rect.x -= 3
    elif right:
        platform.rect.x += 3
    
    ball.rect.x += speed_x
    ball.rect.y += speed_y

    if ball.collide(platform.rect) and ball.rect.y < platform.rect.y - 20:
        speed_y *= -1

    if ball.rect.y < 0:
        speed_y *= -1
    
    if ball.rect.x > 450 or ball.rect.x < 0:
        speed_x *= -1
    
    if ball.rect.y > platform.rect.y + 20:
        display.blit(finish.render(finish_lose, True, (255, 0, 0)), (150, 300) )
        game_over = True
    
    if len(enemies) == 0:
        display.blit(finish.render(finish_win, True, (0, 0, 255)), (150, 300) )
        game_over = True

    
    platform.draw()
    ball.draw()

    
    clock.tick(100)
    pygame.display.update()
pygame.display.update()
