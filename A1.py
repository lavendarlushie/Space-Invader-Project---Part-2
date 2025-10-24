import pygame
import math
import random

screen_width = 800
screen_height = 500
player_start_x = 370
player_start_y = 380
enemy_start_y_min=50
enemy_start_y_max=150
enemy_speed_x=4
emeny_speed_y=40
bullet_speed_y=10
collision_distance=27

pygame.init()
screen=pygame.display.set_mode((screen_width, screen_height))
background=pygame.image.load('background.png')
pygame.display.set_caption("Space Invaders")
icon=pygame.image.load('ufo.png')
pygame.display.set_icon(icon)
player_img=pygame.image.load('player.png')
playerX=player_start_x
playerY=player_start_y
playerX_change=0
enemy_img=[]
enemyX=[]
enemyY=[]
enemyX_change=[]
enemyY_change=[]
num_of_enemies=6

for i in range(num_of_enemies):
    enemy_img.append(pygame.image.load('enemy.png'))
    enemyX.append(random.randint(0, screen_width - 64))
    enemyY.append(random.randint(enemy_start_y_min, enemy_start_y_max))
    enemyX_change.append(enemy_speed_x)
    enemyY_change.append(emeny_speed_y)
    
bullet_img=pygame.image.load('bullet.png')
bulletX=0
bulletY=player_start_y
bulletX_change=0
bulletY_change=bullet_speed_y
bullet_state="ready"

Score_value=0
font=pygame.font.Font('freesansbold.ttf',32)
textX=10
textY=10
over_font=pygame.font.Font('freesansbold.ttf',64)   
def show_score(x,y):
    score=font.render("Score : "+str(Score_value),True,(255,255,255))
    screen.blit(score,(x,y))
    
def game_over_text():
    over_text=over_font.render("GAME OVER",True,(255,255,255))
    screen.blit(over_text,(200,250))

def player(x,y):
    screen.blit(player_img,(x,y))
    
def enemy(x,y,i):
    screen.blit(enemy_img[i],(x,y))
    
def fire_bullet(x,y):
    global bullet_state
    bullet_state="fire"
    screen.blit(bullet_img,(x+16,y+10))
    
def is_collision(enemyX,enemyY,bulletX,bulletY):
    distance=math.sqrt((math.pow(enemyX-bulletX,2))+(math.pow(enemyY-bulletY,2)))
    if distance<collision_distance:
        return True
    else:
        return False                                                                                                              
running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                playerX_change=-5
            if event.key==pygame.K_RIGHT:
                playerX_change=5
            if event.key==pygame.K_SPACE:
                if bullet_state=="ready":
                    bulletX=playerX
                    fire_bullet(bulletX,bulletY)
        if event.type==pygame.KEYUP:
            if event.key==pygame.K_LEFT or event.key==pygame.K_RIGHT:
                playerX_change=0
                
    playerX+=playerX_change
    if playerX<=0:
        playerX=0
    elif playerX>=screen_width-64:
        playerX=screen_width-64
        
    for i in range(num_of_enemies):
        if enemyY[i]>440:
            for j in range(num_of_enemies):
                enemyY[j]=2000
            game_over_text()
            break
            
        enemyX[i]+=enemyX_change[i]
        if enemyX[i]<=0:
            enemyX_change[i]=enemy_speed_x
            enemyY[i]+=enemyY_change[i]
        elif enemyX[i]>=screen_width-64:
            enemyX_change[i]=-enemy_speed_x
            enemyY[i]+=enemyY_change[i]
            
        collision=is_collision(enemyX[i],enemyY[i],bulletX,bulletY)
        if collision:
            bulletY=player_start_y
            bullet_state="ready"
            Score_value+=1
            enemyX[i]=random.randint(0, screen_width - 64)
            enemyY[i]=random.randint(enemy_start_y_min, enemy_start_y_max)
            
        enemy(enemyX[i],enemyY[i],i)
        
    if bulletY<=0:
        bulletY=player_start_y
        bullet_state="ready"
        
    if bullet_state=="fire":
        fire_bullet(bulletX,bulletY)
        bulletY-=bulletY_change
        
    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()
    
running=True
while running:
    screen.fill((0,0,0))
    screen.blit(background,(0,0))
    
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_LEFT:
                playerX_change=-5
            if event.key==pygame.K_RIGHT:
                playerX_change=5
            if event.key==pygame.K_SPACE:
                if bullet_state=="ready":
                    bulletX=playerX
                    fire_bullet(bulletX,bulletY)
        if event.type==pygame.KEYUP and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
            playerX_change=0
    playerX+=playerX_change
    playerX=max(0, min(playerX, screen_width-64))
    for i in range(num_of_enemies):
        if enemyY[i]>340:
            for j in range(num_of_enemies):
                enemyY[j]=2000
            game_over_text()
            break
        enemyX[i]+=enemyX_change[i]
        if enemyX[i]<=0 or enemyX[i]>=screen_width-64:
            enemyX_change[i] *= -1
            enemyY[i]+=enemyY_change[i]
        if is_collision(enemyX[i],enemyY[i],bulletX,bulletY):
            bulletY=player_start_y
            bullet_state="ready"
            Score_value+=1
            enemyX[i]=random.randint(0, screen_width - 64)
            enemyY[i]=random.randint(enemy_start_y_min, enemy_start_y_max)
        enemy(enemyX[i],enemyY[i],i)
    if bulletY<=0:
        bulletY=player_start_y
        bullet_state="ready"
    elif bullet_state=="fire":
        fire_bullet(bulletX,bulletY)
        bulletY-=bulletY_change
    player(playerX,playerY)
    show_score(textX,textY)
    pygame.display.update()    
    