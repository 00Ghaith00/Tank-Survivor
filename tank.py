import pygame
import os
from random import randrange,choice
from math import sqrt

pygame.display.init()
pygame.font.init()
pygame.mixer.init()
pygame.display.set_caption("Tank survivor")

[(WIDTH, HEIGHT)] =pygame.display.get_desktop_sizes()
WIN = pygame.display.set_mode((WIDTH, HEIGHT))

TANK_HIT = pygame.USEREVENT + 1
PERK_HIT = pygame.USEREVENT + 2

TANK_FONT = pygame.font.SysFont('Arial Black',50)
PERK_FONT = pygame.font.SysFont('Arial Black',25)
SCORE_FONT = pygame.font.SysFont('Arial Black',40)
GAME_OVER_FONT = pygame.font.SysFont('Arial Black',100)

LOADING_SOUND = pygame.mixer.Sound(os.path.join('Assets','Load.wav'))
TANK_SOUND = pygame.mixer.Sound(os.path.join('Assets','Engine.mp3'))
INTRO_SOUND = pygame.mixer.Sound(os.path.join('Assets','Intro.ogg'))
PRESS_SOUND = pygame.mixer.Sound(os.path.join('Assets','Press.flac'))
TANK_HIT_SOUND = pygame.mixer.Sound(os.path.join('Assets','Tank_hit.mp3'))
ROCKET_HIT_SOUND = pygame.mixer.Sound(os.path.join('Assets','Rocket_hit.mp3'))
CHANGE_MAP_SOUND = pygame.mixer.Sound(os.path.join('Assets','Change_map.mp3'))
SHOOT_SOUND = pygame.mixer.Sound(os.path.join('Assets','Shoot.mp3'))
EXPLOSION_SOUND = pygame.mixer.Sound(os.path.join('Assets','Explosion.mp3'))
PERK_SOUND = pygame.mixer.Sound(os.path.join('Assets','Perk.mp3'))
GAME_OVER_SOUND = pygame.mixer.Sound(os.path.join('Assets','Game_over.mp3'))

BACKGROUND_IMG =pygame.image.load(os.path.join("Assets","Background.png"))
BACKGROUND=pygame.transform.scale(BACKGROUND_IMG,(WIDTH,HEIGHT))
KEYS_IMG =pygame.image.load(os.path.join("Assets","Keys.png"))
KEYS=pygame.transform.scale(KEYS_IMG,(WIDTH,HEIGHT))
TANK_SURVIVOR_IMG =pygame.image.load(os.path.join("Assets","Tank_survivor.png"))
TANK_SURVIVOR=pygame.transform.scale(TANK_SURVIVOR_IMG,(WIDTH,HEIGHT))
START_IMG =pygame.image.load(os.path.join("Assets","Start.png"))
START=pygame.transform.scale(START_IMG,(WIDTH,HEIGHT))
CHOOSE_IMG =pygame.image.load(os.path.join("Assets","Choose_tank.png"))
CHOOSE=pygame.transform.scale(CHOOSE_IMG,(WIDTH,HEIGHT))
PAUSE_IMG =pygame.image.load(os.path.join("Assets","Pause.png"))
PAUSE=pygame.transform.scale(PAUSE_IMG,(WIDTH,HEIGHT))
EXIT_IMG =pygame.image.load(os.path.join("Assets","Exit.png"))
EXIT=pygame.transform.scale(EXIT_IMG,(WIDTH,HEIGHT))

LOADING_IMG =pygame.image.load(os.path.join("Assets","Loading.png"))
LOADING=pygame.transform.scale(LOADING_IMG,(300,300))

ROAD1_IMG =pygame.image.load(os.path.join("Assets","Road1.png"))
ROAD1_IMG=pygame.transform.rotate(ROAD1_IMG,90)
ROAD1=pygame.transform.scale(ROAD1_IMG,(WIDTH,HEIGHT))

ROAD2_IMG = pygame.image.load(os.path.join("Assets", "Road2.png"))
ROAD2_IMG = pygame.transform.rotate(ROAD2_IMG, 90)
ROAD2 = pygame.transform.scale(ROAD2_IMG, (WIDTH, HEIGHT))

ROAD3_IMG = pygame.image.load(os.path.join("Assets", "Road3.png"))
ROAD3_IMG = pygame.transform.rotate(ROAD3_IMG, 90)
ROAD3 = pygame.transform.scale(ROAD3_IMG, (WIDTH, HEIGHT))

ROAD4_IMG = pygame.image.load(os.path.join("Assets", "Road4.png"))
ROAD4_IMG = pygame.transform.rotate(ROAD4_IMG, 90)
ROAD4 = pygame.transform.scale(ROAD4_IMG, (WIDTH, HEIGHT))

ROAD5_IMG = pygame.image.load(os.path.join("Assets", "Road5.png"))
ROAD5_IMG = pygame.transform.rotate(ROAD5_IMG, 90)
ROAD5 = pygame.transform.scale(ROAD5_IMG, (WIDTH, HEIGHT))

ROAD6_IMG = pygame.image.load(os.path.join("Assets", "Road6.png"))
ROAD6_IMG = pygame.transform.rotate(ROAD6_IMG, 90)
ROAD6 = pygame.transform.scale(ROAD6_IMG, (WIDTH, HEIGHT))

ROAD7_IMG = pygame.image.load(os.path.join("Assets", "Road7.png"))
ROAD7_IMG = pygame.transform.rotate(ROAD7_IMG, 90)
ROAD7 = pygame.transform.scale(ROAD7_IMG, (WIDTH, HEIGHT))

ROAD8_IMG = pygame.image.load(os.path.join("Assets", "Road8.png"))
ROAD8_IMG = pygame.transform.rotate(ROAD8_IMG, 90)
ROAD8 = pygame.transform.scale(ROAD8_IMG, (WIDTH, HEIGHT))

ROAD9_IMG = pygame.image.load(os.path.join("Assets", "Road9.png"))
ROAD9_IMG = pygame.transform.rotate(ROAD9_IMG, 90)
ROAD9 = pygame.transform.scale(ROAD9_IMG, (WIDTH, HEIGHT))

ROADS = [ROAD1, ROAD2, ROAD3, ROAD4, ROAD5, ROAD6, ROAD7, ROAD8, ROAD9]

TANK_WIDTH,TANK_HEIGHT=120,60

TANK1_IMG = pygame.image.load(os.path.join("Assets", "Tank1.png"))
TANK1_BIG = pygame.transform.scale(TANK1_IMG, (200,400))
TANK1_IMG = pygame.transform.rotate(TANK1_IMG, 90)
TANK1 = pygame.transform.scale(TANK1_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK1_D_IMG = pygame.image.load(os.path.join("Assets", "Tank1_D.png"))
TANK1_D_IMG = pygame.transform.rotate(TANK1_D_IMG, 90)
TANK1_D = pygame.transform.scale(TANK1_D_IMG, (100,100))

TANK2_IMG = pygame.image.load(os.path.join("Assets", "Tank2.png"))
TANK2_BIG = pygame.transform.scale(TANK2_IMG, (200,400))
TANK2_IMG = pygame.transform.rotate(TANK2_IMG, 90)
TANK2 = pygame.transform.scale(TANK2_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK2_D_IMG = pygame.image.load(os.path.join("Assets", "Tank2_D.png"))
TANK2_D_IMG = pygame.transform.rotate(TANK2_D_IMG, 90)
TANK2_D = pygame.transform.scale(TANK2_D_IMG, (100, 100))

TANK3_IMG = pygame.image.load(os.path.join("Assets", "Tank3.png"))
TANK3_BIG = pygame.transform.scale(TANK3_IMG, (200,400))
TANK3_IMG = pygame.transform.rotate(TANK3_IMG, 90)
TANK3 = pygame.transform.scale(TANK3_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK3_D_IMG = pygame.image.load(os.path.join("Assets", "Tank3_D.png"))
TANK3_D_IMG = pygame.transform.rotate(TANK3_D_IMG, 90)
TANK3_D = pygame.transform.scale(TANK3_D_IMG, (100, 100))

TANK4_IMG = pygame.image.load(os.path.join("Assets", "Tank4.png"))
TANK4_BIG = pygame.transform.scale(TANK4_IMG, (200,400))
TANK4_IMG = pygame.transform.rotate(TANK4_IMG, 90)
TANK4 = pygame.transform.scale(TANK4_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK4_D_IMG = pygame.image.load(os.path.join("Assets", "Tank4_D.png"))
TANK4_D_IMG = pygame.transform.rotate(TANK4_D_IMG, 90)
TANK4_D = pygame.transform.scale(TANK4_D_IMG, (100, 100))

TANK5_IMG = pygame.image.load(os.path.join("Assets", "Tank5.png"))
TANK5_BIG = pygame.transform.scale(TANK5_IMG, (200,400))
TANK5_IMG = pygame.transform.rotate(TANK5_IMG, 90)
TANK5 = pygame.transform.scale(TANK5_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK5_D_IMG = pygame.image.load(os.path.join("Assets", "Tank5_D.png"))
TANK5_D_IMG = pygame.transform.rotate(TANK5_D_IMG, 90)
TANK5_D = pygame.transform.scale(TANK5_D_IMG, (100, 100))

TANK6_IMG = pygame.image.load(os.path.join("Assets", "Tank6.png"))
TANK6_BIG = pygame.transform.scale(TANK6_IMG, (200,400))
TANK6_IMG = pygame.transform.rotate(TANK6_IMG, 90)
TANK6 = pygame.transform.scale(TANK6_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK6_D_IMG = pygame.image.load(os.path.join("Assets", "Tank6_D.png"))
TANK6_D_IMG = pygame.transform.rotate(TANK6_D_IMG, 90)
TANK6_D = pygame.transform.scale(TANK6_D_IMG, (100, 100))

TANK7_IMG = pygame.image.load(os.path.join("Assets", "Tank7.png"))
TANK7_BIG = pygame.transform.scale(TANK7_IMG, (200,400))
TANK7_IMG = pygame.transform.rotate(TANK7_IMG, 90)
TANK7 = pygame.transform.scale(TANK7_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK7_D_IMG = pygame.image.load(os.path.join("Assets", "Tank7_D.png"))
TANK7_D_IMG = pygame.transform.rotate(TANK7_D_IMG, 90)
TANK7_D = pygame.transform.scale(TANK7_D_IMG, (100, 100))

TANK8_IMG = pygame.image.load(os.path.join("Assets", "Tank8.png"))
TANK8_BIG = pygame.transform.scale(TANK8_IMG, (200,400))
TANK8_IMG = pygame.transform.rotate(TANK8_IMG, 90)
TANK8 = pygame.transform.scale(TANK8_IMG, (TANK_WIDTH,TANK_HEIGHT))

TANK8_D_IMG = pygame.image.load(os.path.join("Assets", "Tank8_D.png"))
TANK8_D_IMG = pygame.transform.rotate(TANK8_D_IMG, 90)
TANK8_D = pygame.transform.scale(TANK8_D_IMG, (100, 100))

BULLET_IMG = pygame.image.load(os.path.join("Assets", "Bullet.png"))
BULLET_IMG = pygame.transform.rotate(BULLET_IMG, 270)
BULLET = pygame.transform.scale(BULLET_IMG, (30, 30))
 
ROCKET_S_IMG = pygame.image.load(os.path.join("Assets", "Rocket_S.png"))
ROCKET_S_IMG = pygame.transform.rotate(ROCKET_S_IMG, 90)
ROCKET_S = pygame.transform.scale(ROCKET_S_IMG, (100, 50))
 
ROCKET_M_IMG = pygame.image.load(os.path.join("Assets", "Rocket_M.png"))
ROCKET_M_IMG = pygame.transform.rotate(ROCKET_M_IMG, 90)
ROCKET_M = pygame.transform.scale(ROCKET_M_IMG, (125, 40))
 
ROCKET_L_IMG = pygame.image.load(os.path.join("Assets", "Rocket_L.png"))
ROCKET_L = pygame.transform.scale(ROCKET_L_IMG, (70,125))
 
SPEED_IMG = pygame.image.load(os.path.join("Assets", "Speed.png"))
SPEED = pygame.transform.scale(SPEED_IMG, (50, 50))
 
HEALTH_IMG = pygame.image.load(os.path.join("Assets", "Health.png"))
HEALTH = pygame.transform.scale(HEALTH_IMG, (50, 50))
 
FIRE_RATE_IMG = pygame.image.load(os.path.join("Assets", "Fire_rate.png"))
FIRE_RATE = pygame.transform.scale(FIRE_RATE_IMG, (50, 50))
 
SHIELD_IMG = pygame.image.load(os.path.join("Assets", "Shield.png"))
SHIELD = pygame.transform.scale(SHIELD_IMG, (50, 50))

PERKS = [SPEED,HEALTH,FIRE_RATE,SHIELD]

BORDER=150

FPS=60

TEXT_YPOS=25
TEXT_XPOS=55

BULLET_SPEED = 12
ROCKET_M_SPEED = 12
ROCKET_S_SPEED = 15
ROCKET_L_SPEED = 5

WHITE=(255,255,255)
RED=(255,0,0)
GREEN=(0,255,0)
BLUE=(0,0,255)
YELLOW=(255,255,0)
GRAY=(128,128,128)
CYAN=(0,255,255)
ORANGE=(255,165,0)
BROWN=(128, 0, 0)

class Bullet:
    def __init__(self,bullet,dir):
        self.bullet=bullet
        self.dir=dir

class Rocket:
    def __init__(self,rocket_x_rect,rocket_x_health,rocket_x_ypos=False):
        self.rocket_x_rect=rocket_x_rect
        self.rocket_x_health=rocket_x_health
        self.rocket_x_ypos=rocket_x_ypos

    def sub1(self):
        self.rocket_x_health-=1

def choose_tank(keys_pressed):
    tank_big=tank=tank_off=False
    Health,Speed,Fire_rate=0,0,0
    if keys_pressed[pygame.K_1] or keys_pressed[pygame.K_KP1]:
        tank_big,tank,tank_off=TANK1_BIG,TANK1,TANK1_D
        Health,Speed,Fire_rate=100,30,3
    elif keys_pressed[pygame.K_2] or keys_pressed[pygame.K_KP2]:
        tank_big,tank,tank_off=TANK2_BIG,TANK2,TANK2_D
        Health,Speed,Fire_rate=125,25,3
    elif keys_pressed[pygame.K_3] or keys_pressed[pygame.K_KP3]:
        tank_big,tank,tank_off=TANK3_BIG,TANK3,TANK3_D
        Health,Speed,Fire_rate=150,25,2
    elif keys_pressed[pygame.K_4] or keys_pressed[pygame.K_KP4]:
        tank_big,tank,tank_off=TANK4_BIG,TANK4,TANK4_D
        Health,Speed,Fire_rate=75,30,4
    elif keys_pressed[pygame.K_5] or keys_pressed[pygame.K_KP5]:
        tank_big,tank,tank_off=TANK5_BIG,TANK5,TANK5_D
        Health,Speed,Fire_rate=100,35,2
    elif keys_pressed[pygame.K_6] or keys_pressed[pygame.K_KP6]:
        tank_big,tank,tank_off=TANK6_BIG,TANK6,TANK6_D
        Health,Speed,Fire_rate=75,35,3
    elif keys_pressed[pygame.K_7] or keys_pressed[pygame.K_KP7]:
        tank_big,tank,tank_off=TANK7_BIG,TANK7,TANK7_D
        Health,Speed,Fire_rate=125,30,2
    elif keys_pressed[pygame.K_8] or keys_pressed[pygame.K_KP8]:
        tank_big,tank,tank_off=TANK8_BIG,TANK8,TANK8_D
        Health,Speed,Fire_rate=100,25,4
    return (tank_big,tank,tank_off,Health,Speed,Fire_rate)

def handle_bullets(bullets):
    for bullet_class in bullets:
        if bullet_class.dir=="RIGHT":
            bullet_class.bullet.x += BULLET_SPEED
        elif bullet_class.dir=="UP":
            bullet_class.bullet.y -= BULLET_SPEED
        elif bullet_class.dir=="DOWN":
            bullet_class.bullet.y += BULLET_SPEED
        elif bullet_class.dir=="RIGHT_UP":
            bullet_class.bullet.x += BULLET_SPEED-3
            bullet_class.bullet.y -= BULLET_SPEED-3
        elif bullet_class.dir=="RIGHT_DOWN":
            bullet_class.bullet.x += BULLET_SPEED-3
            bullet_class.bullet.y += BULLET_SPEED-3
        
        if bullet_class.bullet.x > WIDTH:
            bullets.remove(bullet_class)
        if bullet_class.bullet.y > HEIGHT-BORDER:
            bullets.remove(bullet_class)
        if bullet_class.bullet.y < BORDER:
            bullets.remove(bullet_class)

def draw_bullet(bullets):
    for bullet_class in bullets:
        WIN.blit(BULLET,(bullet_class.bullet.x,bullet_class.bullet.y))
               
  
def draw_tank_window(tank_big,Health,Speed,Fire_rate):
    WIN.blit(BACKGROUND,(0,0))
    WIN.blit(tank_big,(WIDTH//4,HEIGHT//2-75))
    hp_text=TANK_FONT.render("Health:",1,WHITE)
    sp_text=TANK_FONT.render("Speed:",1,WHITE)
    fr_text=TANK_FONT.render("Fire rate:",1,WHITE)
    hp_value_text=TANK_FONT.render(str(Health),1,GREEN)
    sp_value_text=TANK_FONT.render(str(Speed),1,ORANGE)
    fr_value_text=TANK_FONT.render(str(Fire_rate),1,BLUE)
    WIN.blit(hp_text,(WIDTH//2-30,HEIGHT//2-30))
    WIN.blit(sp_text,(WIDTH//2-30,HEIGHT//2+170))
    WIN.blit(fr_text,(WIDTH//2-30,HEIGHT//2+70))
    WIN.blit(hp_value_text,(WIDTH//2+200,HEIGHT//2-30))
    WIN.blit(sp_value_text,(WIDTH//2+200,HEIGHT//2+170))
    WIN.blit(fr_value_text,(WIDTH//2+250,HEIGHT//2+70))
    pygame.display.update()
    pygame.time.delay(4000)

def draw_stats_window(Health,Speed,Fire_rate,shield,score):
    hp_text=PERK_FONT.render("Health:",1,WHITE)
    sp_text=PERK_FONT.render("Speed:",1,WHITE)
    fr_text=PERK_FONT.render("Fire rate:",1,WHITE)
    sh_text=PERK_FONT.render("Shield:",1,WHITE)
    sc_text=SCORE_FONT.render("Score:",1,WHITE)
    hp_value_text=PERK_FONT.render(str(Health),1,GREEN)
    sp_value_text=PERK_FONT.render(str(Speed*5),1,ORANGE)
    fr_value_text=PERK_FONT.render(str(Fire_rate),1,YELLOW)
    if shield:
        sh_value_text=PERK_FONT.render("ON",1,BLUE)
    else:
        sh_value_text=PERK_FONT.render("OFF",1,GRAY)
    sc_value_text=SCORE_FONT.render(str(score),1,CYAN)
    WIN.blit(hp_text,(TEXT_XPOS,TEXT_YPOS))
    WIN.blit(hp_value_text,(TEXT_XPOS+110,TEXT_YPOS))
    WIN.blit(sh_text,(TEXT_XPOS+320,TEXT_YPOS))
    WIN.blit(sh_value_text,(TEXT_XPOS+430,TEXT_YPOS))
    WIN.blit(sc_text,(TEXT_XPOS+585,TEXT_YPOS))
    WIN.blit(sc_value_text,(TEXT_XPOS+750,TEXT_YPOS))
    WIN.blit(sp_text,(TEXT_XPOS+950,TEXT_YPOS))
    WIN.blit(sp_value_text,(TEXT_XPOS+1060,TEXT_YPOS))
    WIN.blit(fr_text,(TEXT_XPOS+1265,TEXT_YPOS))
    WIN.blit(fr_value_text,(TEXT_XPOS+1405,TEXT_YPOS))
        

def draw_final_score(score):
    go_text=GAME_OVER_FONT.render("Game Over",1,RED)
    WIN.blit(go_text,(WIDTH//2-300,HEIGHT//2-150))
    sc_text=GAME_OVER_FONT.render("Score:",1,WHITE)
    sc_value_text=GAME_OVER_FONT.render(str(score),1,CYAN)
    WIN.blit(sc_text,(WIDTH//2-300,HEIGHT//2))
    WIN.blit(sc_value_text,(WIDTH//2+75,HEIGHT//2))
    pygame.time .delay(1000)
    pygame.display.update()
    GAME_OVER_SOUND.play()
    pygame.time .delay(5000)
   
    
def draw_load_window(load):
    INTRO_SOUND.stop()
    LOADING_SOUND.play()
    if load:
        for i in range(len(ROADS)):
            WIN.blit(ROADS[i],(0,0))
            WIN.blit(LOADING,(WIDTH//2-LOADING.get_width()//2,HEIGHT//2-LOADING.get_height()//2))
            pygame.display.update()
            pygame.time.delay(1500)


def draw_start_window():
    INTRO_SOUND.play(loops=-1)
    WIN.blit(TANK_SURVIVOR,(0,0))
    pygame.display.update()
    pygame.time.delay(2000)
    return "start_true"

def draw_keys_window():
    PRESS_SOUND.play()
    WIN.blit(KEYS,(0,0))
    pygame.display.update()
    pygame.time.delay(4000)
    return "keys_true"
    
def draw_pause_window():
    INTRO_SOUND.stop()
    TANK_SOUND.stop()
    WIN.blit(PAUSE,(0,0))
    pygame.display.update()
    return "pause_true"
      
def draw_continue_window():
    WIN.blit(START,(0,0))
    pygame.display.update()
    return "continue_true"
    
def draw_choose_window():
    WIN.blit(CHOOSE,(0,0))
    pygame.display.update()
    return "choose_true"

def draw_exit_window():
    WIN.blit(EXIT,(0,0))
    pygame.display.update()
    return "exit_true"
    

def draw_tank(road,tank_modif,tank_rect,hit_box_change,explode,tank_off):
    WIN.blit(road,(0,0))
    if explode:
        WIN.blit(tank_off,(tank_rect.x,tank_rect.y-tank_rect.height//2))
    else:
        if hit_box_change:
            WIN.blit(tank_modif,(tank_rect.x-20,tank_rect.y-20))
        else:
            WIN.blit(tank_modif,(tank_rect.x,tank_rect.y))
    

def tank_movement(keys_pressed,tank,tank_rect,Speed,hit_box_change):
    dir="RIGHT"
    tank_modif=tank
    tank_copy=pygame.Rect.copy(tank_rect)
    pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,TANK_WIDTH,TANK_HEIGHT)
    if (keys_pressed[pygame.K_LEFT] and keys_pressed[pygame.K_UP]) and (tank_rect.x>Speed and tank_rect.y>BORDER):
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50)
        tank_modif = pygame.transform.rotate(tank, 315)
        tank_rect.x-=Speed-1
        tank_rect.y-=Speed-1
        hit_box_change=True
        dir="RIGHT_DOWN"
    elif (keys_pressed[pygame.K_LEFT] and keys_pressed[pygame.K_DOWN]) and (tank_rect.x>Speed and tank_rect.y<HEIGHT-TANK_HEIGHT-BORDER):
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50)
        tank_modif = pygame.transform.rotate(tank, 45)
        tank_rect.x-=Speed-1
        tank_rect.y+=Speed-1
        hit_box_change=True
        dir="RIGHT_UP"
    elif (keys_pressed[pygame.K_RIGHT] and keys_pressed[pygame.K_UP]) and (tank_rect.x<WIDTH-TANK_WIDTH-Speed and tank_rect.y>BORDER):
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50)
        tank_modif = pygame.transform.rotate(tank, 45)
        tank_rect.x+=Speed-1
        tank_rect.y-=Speed-1
        hit_box_change=True
        dir="RIGHT_UP"
    elif (keys_pressed[pygame.K_RIGHT] and keys_pressed[pygame.K_DOWN]) and (tank_rect.x<WIDTH-TANK_WIDTH-Speed and tank_rect.y<HEIGHT-TANK_HEIGHT-BORDER):
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50,sqrt(TANK_WIDTH**2+TANK_HEIGHT**2)-50)
        tank_modif = pygame.transform.rotate(tank, 315)
        tank_rect.x+=Speed-1
        tank_rect.y+=Speed-1
        hit_box_change=True
        dir="RIGHT_DOWN"
    elif keys_pressed[pygame.K_LEFT] and tank_rect.x>Speed:
        tank_rect.x-=Speed
        hit_box_change=False
    elif keys_pressed[pygame.K_RIGHT] and tank_rect.x<WIDTH-TANK_WIDTH-Speed :
        tank_rect.x+=Speed
        hit_box_change=False
    elif keys_pressed[pygame.K_UP] and tank_rect.y>BORDER:
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,TANK_HEIGHT,TANK_WIDTH)
        tank_modif = pygame.transform.rotate(tank, 90)
        tank_rect.y-=Speed
        hit_box_change=False
        dir="UP"
    elif keys_pressed[pygame.K_DOWN] and tank_rect.y<HEIGHT-TANK_HEIGHT-BORDER:
        pygame.Rect.update(tank_rect,tank_copy.x,tank_copy.y,TANK_HEIGHT,TANK_WIDTH)
        tank_modif = pygame.transform.rotate(tank, 270)
        tank_rect.y+=Speed
        hit_box_change=False
        dir="DOWN"   
    return tank_modif,hit_box_change,dir

def handle_rocket_l(rockets_l,tank_rect,bullets):
    for rocket_l_class in rockets_l:
        if rocket_l_class.rocket_x_ypos==0:
            rocket_l_class.rocket_x_rect.y+=ROCKET_L_SPEED
            if (rocket_l_class.rocket_x_rect.y>HEIGHT) and (rocket_l_class in rockets_l):
                rockets_l.remove(rocket_l_class)
        if rocket_l_class.rocket_x_ypos==HEIGHT:
            rocket_l_class.rocket_x_rect.y-=ROCKET_L_SPEED
            if rocket_l_class.rocket_x_rect.y<0:
                if rocket_l_class in rockets_l:
                    rockets_l.remove(rocket_l_class)
        if tank_rect.colliderect(rocket_l_class.rocket_x_rect):
            pygame.event.post(pygame.event.Event(TANK_HIT))
            if rocket_l_class in rockets_l:
                rockets_l.remove(rocket_l_class)
           
        

        for bullet_class in bullets:
            if bullet_class.bullet.colliderect(rocket_l_class.rocket_x_rect):
                bullets.remove(bullet_class)
                rocket_l_class.sub1()
                if rocket_l_class.rocket_x_health==0:
                    ROCKET_HIT_SOUND.play()
                    if rocket_l_class in rockets_l:
                        rockets_l.remove(rocket_l_class)
                   

    
        

def draw_rocket_l(rockets_l):
    for rocket_l_class in rockets_l:
        if rocket_l_class.rocket_x_ypos==HEIGHT:
            WIN.blit(ROCKET_L,(rocket_l_class.rocket_x_rect.x,rocket_l_class.rocket_x_rect.y))
        elif rocket_l_class.rocket_x_ypos==0:
            ROCKET_L_NEW = pygame.transform.rotate(ROCKET_L,180)
            WIN.blit(ROCKET_L_NEW,(rocket_l_class.rocket_x_rect.x,rocket_l_class.rocket_x_rect.y))

        

def handle_rocket_m(rockets_m,tank_rect,bullets):
    for rocket_m_class in rockets_m:
        rocket_m_class.rocket_x_rect.x-=ROCKET_M_SPEED
    
        if (rocket_m_class.rocket_x_rect.x<0) and (rocket_m_class in rockets_m):
            rockets_m.remove(rocket_m_class)

        if tank_rect.colliderect(rocket_m_class.rocket_x_rect):
            pygame.event.post(pygame.event.Event(TANK_HIT))
            if rocket_m_class in rockets_m:
                rockets_m.remove(rocket_m_class)

        for bullet_class in bullets:
            if  bullet_class.bullet.colliderect(rocket_m_class.rocket_x_rect):
                bullets.remove(bullet_class)
                rocket_m_class.sub1()
                if rocket_m_class.rocket_x_health==0:
                    ROCKET_HIT_SOUND.play()
                    if rocket_m_class in rockets_m:
                        rockets_m.remove(rocket_m_class)

def draw_rocket_m(rockets_m):
    for rocket_m_class in rockets_m:
        WIN.blit(ROCKET_M,(rocket_m_class.rocket_x_rect.x,rocket_m_class.rocket_x_rect.y)) 

def handle_rocket_s(rockets_s,tank_rect,bullets):
    for rocket_s in rockets_s:
        rocket_s.x-=ROCKET_S_SPEED
        if tank_rect.x<rocket_s.x<tank_rect.x+1000:
            if rocket_s.y>tank_rect.y+20:
                rocket_s.y-=ROCKET_S_SPEED-5
            elif rocket_s.y<tank_rect.y-20:
                rocket_s.y+=ROCKET_S_SPEED-5

        if (rocket_s.x<0) and (rocket_s in rockets_s):
            rockets_s.remove(rocket_s)

        if tank_rect.colliderect(rocket_s):
            pygame.event.post(pygame.event.Event(TANK_HIT))
            if rocket_s in rockets_s:
                rockets_s.remove(rocket_s)

        for bullet_class in bullets:
            if bullet_class.bullet.colliderect(rocket_s):
                bullets.remove(bullet_class)
                ROCKET_HIT_SOUND.play()
                if rocket_s in rockets_s:
                    rockets_s.remove(rocket_s)


def draw_rocket_s(rockets_s):
    for rocket_s in rockets_s:
        WIN.blit(ROCKET_S,(rocket_s.x,rocket_s.y))         
   
       
def main(start = True,contin=True,choose=False,load=True):
    clock = pygame.time.Clock()
    rockets_s = []
    rockets_m = []
    rockets_l = []
    bullets = []
    run = True
    pause=False
    begin=False
    tank_big=False
    keys=False
    game=False
    auto_move=True
    draw=False
    shield=False
    explode=False
    perk_activated=False
    skip=True
    score=0
    score_copy=0
    time=0
    activate_perk_time=0
    perk_on_time=0
    perk_time=0
    rocket_m_time=0
    rocket_s_time=0
    rocket_l_time=0
    rocket_m_health=2
    rocket_l_health=3
    
    while run:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT: 
                run = False
                pygame.quit()
            if event.type == pygame.KEYDOWN:
                if game==False:   
                    PRESS_SOUND.play()
            if event.type == TANK_HIT:
                if shield:
                    shield=False
                    TANK_HIT_SOUND.play()
                else:
                    Health-=25
                    if Health==0:
                        EXPLOSION_SOUND.play()
                        explode=True
                    else:
                        TANK_HIT_SOUND.play()
            if event.type == PERK_HIT :
                    draw=False
                    PERK_SOUND.play()
                    if perk==HEALTH:
                        if Health<200:
                            Health+=25
                    elif perk==SHIELD:
                        shield=True
                    elif perk==SPEED:
                        perk_activated=True
                        Speed+=4
                    else :
                        perk_activated=True
                        Fire_rate*=3
                        bullet_time//=2

        if pause:
            keys_pressed=pygame.key.get_pressed()
            if keys_pressed[pygame.K_RETURN]:
                run = False
                pygame.quit()
            if keys_pressed[pygame.K_SPACE]:
                PRESS_SOUND.play()
                pause=False
                if game==False:
                    INTRO_SOUND.play(loops=-1)
        keys_pressed=pygame.key.get_pressed()
        if keys_pressed[pygame.K_ESCAPE]:
            draw_pause_window()
            pause=True
         
        if start and pause==False :
            draw_start_window()
            start=False
            
        if contin and pause==False:
            draw_continue_window()
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    PRESS_SOUND.play()
                    if event.key == pygame.K_RETURN:   
                        keys= True
                        contin=False   

        if keys and pause==False:
            draw_keys_window()
            keys=False
            choose= True
                
        if choose and pause==False:
            draw_choose_window()
            keys_pressed=pygame.key.get_pressed()
            (tank_big,tank,tank_off,Health,Speed,Fire_rate)=choose_tank(keys_pressed)
            tank_rect=pygame.Rect(-200,HEIGHT//2-30,TANK_WIDTH,TANK_HEIGHT)
            tank_modif=tank
            if tank_big:
                draw_tank_window(tank_big,Health,Speed,Fire_rate)
                Speed//=5
                bullet_time=Fire_rate*4
                choose= False
                begin=True
                
        if begin and pause==False:
            draw_load_window(load)
            road_indx=randrange(0,9)
            road=ROADS[road_indx]
            begin=False
            game=True
            LOADING_SOUND.stop()
            TANK_SOUND.play()
            
        if game and pause==False:
            hit_box_change=False
            score+=1
            score_copy+=1
            if score_copy==2000:
                score_copy=0
                road_indx=randrange(0,9)
                road=ROADS[road_indx]
                CHANGE_MAP_SOUND.play()
            if tank_rect.x<300 and auto_move:
                tank_rect.x+=2
            else:
                auto_move=False
                keys_pressed=pygame.key.get_pressed()
                tank_modif,hit_box_change,dir=tank_movement(keys_pressed,tank,tank_rect,Speed,hit_box_change)
            draw_tank(road,tank_modif,tank_rect,hit_box_change,explode,tank_off)
            if time< bullet_time:
                time+=1
            keys_pressed=pygame.key.get_pressed()
            if keys_pressed[pygame.K_SPACE] and len(bullets) < Fire_rate and auto_move==False :
                if time>=bullet_time:
                    time=0
                    SHOOT_SOUND.play()
                    if dir=="UP":
                        bullet = pygame.Rect(
                        tank_rect.x + tank_rect.width//2-15, tank_rect.y,BULLET.get_width(),BULLET.get_height())

                    elif dir=="DOWN":
                        bullet = pygame.Rect(
                        tank_rect.x + tank_rect.width//2-15, tank_rect.y+tank_rect.height,BULLET.get_width(),BULLET.get_height())
                    elif dir=="RIGHT_DOWN":
                        bullet = pygame.Rect(
                        tank_rect.x + tank_rect.width, tank_rect.y + tank_rect.height,BULLET.get_width(),BULLET.get_height())
                    elif dir=="RIGHT_UP":
                        bullet = pygame.Rect(
                        tank_rect.x + tank_rect.width, tank_rect.y-25,BULLET.get_width(),BULLET.get_height())
                    else:
                        bullet = pygame.Rect(
                        tank_rect.x + tank_rect.width, tank_rect.y + tank_rect.height//2-15,BULLET.get_width(),BULLET.get_height())
                    bullet_class=Bullet(bullet,dir)
                    bullets.append(bullet_class)
            if bullets:
                handle_bullets(bullets)
                draw_bullet(bullets)

            rocket_m_time+=1
            if rocket_m_time>25 and auto_move==False and len(rockets_m)<7:
                rocket_m_time=0
                rocket_m_rect=pygame.Rect(WIDTH,choice(range(BORDER,HEIGHT-BORDER,20)),ROCKET_M.get_width(),ROCKET_M.get_height())
                rocket_m_class=Rocket(rocket_m_rect,rocket_m_health)
                rockets_m.append(rocket_m_class)
            if rockets_m:
                handle_rocket_m(rockets_m,tank_rect,bullets)
                draw_rocket_m(rockets_m)
            
            rocket_s_time+=1
            if rocket_s_time>75 and auto_move==False and len(rockets_s)<3:
                rocket_s_time=0
                rocket_s_rect=pygame.Rect(WIDTH,choice(range(BORDER,HEIGHT-BORDER,20)),ROCKET_S.get_width(),ROCKET_S.get_height())
                rockets_s.append(rocket_s_rect)
            if rockets_s:
                handle_rocket_s(rockets_s,tank_rect,bullets)
                draw_rocket_s(rockets_s)

            rocket_l_time+=1
            if rocket_l_time>100 and auto_move==False and len(rockets_l)<3:
                rocket_l_time=0
                rocket_l_ypos=choice([0,HEIGHT])
                rocket_l_rect=pygame.Rect(choice(range(0,WIDTH-500,50)),rocket_l_ypos,ROCKET_L.get_width(),ROCKET_L.get_height())
                rocket_l_class=Rocket(rocket_l_rect,rocket_l_health,rocket_l_ypos)
                rockets_l.append(rocket_l_class)
            if rockets_l:
                handle_rocket_l(rockets_l,tank_rect,bullets)
                draw_rocket_l(rockets_l)
            
            perk_time+=1
            if perk_time>1000:
                perk_time=0
                perk=choice(PERKS)
                xpos=randrange(0,WIDTH-700)
                ypos=randrange(BORDER,HEIGHT-BORDER-perk.get_height())
                perk_rect=pygame.Rect(xpos,ypos,perk.get_width(),perk.get_height())
                draw=True
                perk_on_time=0
            
            if draw:
                perk_on_time+=1
                WIN.blit(perk,(perk_rect.x,perk_rect.y))
                if tank_rect.colliderect(perk_rect):
                    pygame.event.post(pygame.event.Event(PERK_HIT))

            if perk_on_time>200:
                draw=False

            if perk_activated:
                activate_perk_time+=1

            if activate_perk_time>500:
                activate_perk_time=0
                perk_activated=False
                if perk==FIRE_RATE:
                    Fire_rate//=3
                    bullet_time*=2
                elif perk==SPEED:
                    Speed-=4

            draw_stats_window(Health,Speed,Fire_rate,shield,score)
            pygame.display.update()

        if explode and pause==False:
            if game:
                draw_final_score(score)
                PRESS_SOUND.play()
                game=False
            draw_exit_window()
            keys_pressed=pygame.key.get_pressed()
            if skip:
                skip=False
            else:
                if keys_pressed[pygame.K_SPACE]:
                    start = False
                    contin=False
                    choose=True
                    load=False
                    main(start,contin,choose,load)

                elif keys_pressed[pygame.K_RETURN]:
                    run = False
                    pygame.quit()
            
            
if __name__ == "__main__":
    main()