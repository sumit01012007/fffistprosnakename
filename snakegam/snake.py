import tkinter as tk
import random, winsound

# ---------- SOUND WINDOWS ----------
def fruit_sound():
    tones = [
        (1600,70),
        (1800,60),
        (1500,90),
        (2000,50),
        (1700,80)
    ]
    f,d = random.choice(tones)
    winsound.Beep(f,d)   # <-- FRUIT EAT SOUND ONLY

def boundary_sound():
    winsound.Beep(400,200)

def game_over_sound():
    winsound.Beep(700,140)
    winsound.Beep(500,180)
    winsound.Beep(300,300)


# ---------- CONSTANTS ----------
GAME_WIDTH = 600
GAME_HEIGHT = 400
SPEED = 100
SPACE_SIZE = 20
BODY_PARTS = 3
SNAKE_COLOR = "lime"
FOOD_COLOR = "red"
BG = "black"


class Snake:
    def __init__(self):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []
        for _ in range(BODY_PARTS):
            self.coordinates.append([0, 0])
        for x,y in self.coordinates:
            sq = canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(sq)


class Food:
    def __init__(self):
        x = random.randint(0,(GAME_WIDTH//SPACE_SIZE)-1)*SPACE_SIZE
        y = random.randint(0,(GAME_HEIGHT//SPACE_SIZE)-1)*SPACE_SIZE
        self.coordinates = [x,y]
        canvas.create_oval(x,y,x+SPACE_SIZE,y+SPACE_SIZE, fill=FOOD_COLOR, tag="food")


def next_turn(snake,food):
    x,y = snake.coordinates[0]
    if direction=="up": y -= SPACE_SIZE
    if direction=="down": y += SPACE_SIZE
    if direction=="left": x -= SPACE_SIZE
    if direction=="right": x += SPACE_SIZE

    snake.coordinates.insert(0,(x,y))
    snake.squares.insert(0, canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE,fill=SNAKE_COLOR))

    if x==food.coordinates[0] and y==food.coordinates[1]:
        global score
        score += 1
        label.config(text=f"Score: {score}")
        canvas.delete("food")
        fruit_sound()              # <-- sound ONLY WHEN EAT
        food = Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    if check_collision(snake):
        boundary_sound()
        game_over()
    else:
        window.after(SPEED,next_turn,snake,food)


def change_direction(d):
    global direction
    if d=="left" and direction!="right": direction = d
    elif d=="right" and direction!="left": direction = d
    elif d=="up" and direction!="down": direction = d
    elif d=="down" and direction!="up": direction = d


def check_collision(snake):
    x,y = snake.coordinates[0]
    if x<0 or x>=GAME_WIDTH or y<0 or y>=GAME_HEIGHT: return True
    for body in snake.coordinates[1:]:
        if x==body[0] and y==body[1]: return True
    return False


def game_over():
    canvas.delete("all")
    game_over_sound()
    canvas.create_text(GAME_WIDTH//2,GAME_HEIGHT//2,text="GAME OVER",font=("consolas",40),fill="red")


window = tk.Tk()
window.title("Snake Game")
window.resizable(False,False)

score = 0
direction = "right"

label = tk.Label(window,text=f"Score: {score}",font=("consolas",20))
label.pack()
canvas = tk.Canvas(window,bg=BG,width=GAME_WIDTH,height=GAME_HEIGHT)
canvas.pack()

window.update()

snake = Snake()
food = Food()

window.bind("<Left>",lambda e: change_direction("left"))
window.bind("<Right>",lambda e: change_direction("right"))
window.bind("<Up>",lambda e: change_direction("up"))
window.bind("<Down>",lambda e: change_direction("down"))

next_turn(snake,food)
window.mainloop()