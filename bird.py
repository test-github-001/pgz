import pgzero
from random import randint

BG_WIDTH = 288 # 288 x 512

WIDTH = BG_WIDTH * 3
HEIGHT = 512

is_game_run = True
game_over = Actor("gameover")
game_over.pos = (WIDTH // 2, HEIGHT // 2)

score = 0
score_timeout = 1 # через 1 секунду увеличиваем счет
top_score = 0

# fly speed = bg speed
speed = 50

# BG
bg_frames = 5
bg_list = []
for i in range( bg_frames ): 
    bg = Actor("bg2")
    bg.x = BG_WIDTH * i
    bg_list.append( bg )

# BIRD
BIRD_ANIM_TIME = 0.1
BIRD_FLY_FORCE = 18
bird_images = ["bird0", "bird1", "bird2", "bird1"]
bird = Actor("bird0")
bird.pos = (BG_WIDTH // 2, HEIGHT // 2)
bird.frame = 0
bird.frames = len(bird_images)
bird.frameTime = BIRD_ANIM_TIME
bird.gravity = 5
bird.fly = 0
bird.min_y = 25
bird.max_y = HEIGHT - 25

# PIPES
PIPE_OFFSET = 150
PIPE_TOP_MIN = 50
PIPE_TOP_MAX = HEIGHT - PIPE_OFFSET - 50

pipe_top = Actor("top")
pipe_top.anchor = ("center", "bottom")
pipe_top.x = WIDTH + 50
pipe_top.y = randint(PIPE_TOP_MIN, PIPE_TOP_MAX)

pipe_bot = Actor("bottom")
pipe_bot.anchor = ("center", "top")
pipe_bot.x = pipe_top.x
pipe_bot.y = pipe_top.y + PIPE_OFFSET


def draw():
    screen.clear()

    if is_game_run:
        for i in range( bg_frames ) : bg_list[i].draw()

        bird.draw()

        pipe_top.draw()
        pipe_bot.draw()

        screen.draw.text( score, center=(WIDTH/2, 50), color="yellow", fontsize=40 )
    else:
        game_over.draw()

        screen.draw.text( 'ЖМИ ПРОБЕЛ ДЛЯ СТАРТА', center=(WIDTH/2, 180), color="blue", fontsize=30 )
        screen.draw.text( f'Рекорд: {top_score} очков', center=(WIDTH/2, 320), color="white", fontsize=30 )

def update(dt):
    global is_game_run, score_timeout, top_score, score

    # EXIT if gmae over
    if not is_game_run : return

    # SCORE
    score_timeout -= dt
    if score_timeout <= 0 :
        score += 1
        score_timeout += 1

    # BG
    bg_speed = speed * dt
    for i in range( bg_frames ) : bg_list[i].x -= bg_speed
    if bg_list[0].x < -BG_WIDTH:
        for i in range( bg_frames ) : bg_list[i].x += BG_WIDTH

    # BIRD
    bird.frameTime -= dt
    if bird.frameTime <= 0:
        bird.frameTime = BIRD_ANIM_TIME
        bird.frame += 1
        if bird.frame == bird.frames : bird.frame = 0
        bird.image = bird_images[bird.frame]
    
    if bird.fly > 0:
        bird.fly -= 1
    bird.y += bird.gravity - bird.fly
    if bird.y > bird.max_y : bird.y = bird.max_y
    if bird.y < bird.min_y : bird.y = bird.min_y

    # PIPES
    pipe_top.x -= speed * 2 * dt
    pipe_bot.x = pipe_top.x

    if pipe_bot.x < -50:
        pipe_top.x = WIDTH + 50
        pipe_bot.x = pipe_top.x
        pipe_top.y = randint(PIPE_TOP_MIN, PIPE_TOP_MAX)
        pipe_bot.y = pipe_top.y + PIPE_OFFSET

    # CHECK COLLIDE
    if bird.colliderect(pipe_top) or bird.colliderect(pipe_bot):
        is_game_run = False

        if score > top_score : top_score = score
        score = 0

        pipe_top.x =WIDTH + 50
        pipe_bot.x = pipe_top.x
        pipe_top.y = randint(PIPE_TOP_MIN, PIPE_TOP_MAX)
        pipe_bot.y = pipe_top.y + PIPE_OFFSET

        bird.pos = (BG_WIDTH // 2, HEIGHT // 2)

def on_key_down(key):
    global is_game_run
    if is_game_run:
        if key == keys.SPACE : bird.fly = BIRD_FLY_FORCE
    else:
        is_game_run = True
