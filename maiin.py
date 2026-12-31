import turtle as t
import random as r

t1 = t.Turtle()
t2 = t.Turtle()
t3 = t.Turtle()
t4 = t.Turtle()
t5 = t.Turtle()
t6 = t.Turtle()
t7 = t.Turtle()

list_of_turtles = [t1, t2, t3, t4, t5, t6, t7]

list_of_colors = []
screen = t.Screen()
screen.colormode(255)
index = 0
t1.speed(0)
t2.speed(0)
t3.speed(0)
t4.speed(0)
t5.speed(0)
t6.speed(0)
t7.speed(0)

for i in range(7):
    red = r.randint(0, 255)
    green = r.randint(0, 255)
    blue = r.randint(0, 255)
    tuple_color = (red, green, blue)
    list_of_colors.append(tuple_color)

color_shoosen = t.textinput(
    "bet",
    f"choose ur bet, which index color (0-{len(list_of_colors) - 1}) from those rgb colors {list_of_colors} "
)

try:
    bet_index = int(color_shoosen)
    bet_color = list_of_colors[bet_index]
except (TypeError, ValueError, IndexError):
    bet_color = None
    print("Invalid index, bet ignored.")


def set_postion(turtle, x, y):
    global index
    turtle.penup()
    turtle.shape("turtle")
    turtle.goto(x, y)
    turtle.color(list_of_colors[index])
    index += 1


def race():
    racee = True
    while racee:
        for turtle in list_of_turtles:
            turtle.speed(0)
            random_steps = r.randint(1, 10)
            turtle.fd(random_steps)

            if turtle.xcor() >= 200:
                winner_color = turtle.fillcolor()
                if bet_color is not None and winner_color == bet_color:
                    print(f"turtle {winner_color} is the winner, you win!")
                else:
                    print(f"turtle {winner_color} is the winner, you lose")
                racee = False
                break


set_postion(t1, x=-270, y=-220)
set_postion(t2, x=-270, y=-150)
set_postion(t3, x=-270, y=-80)
set_postion(t4, x=-270, y=-10)
set_postion(t5, x=-270, y=60)
set_postion(t6, x=-270, y=130)
set_postion(t7, x=-270, y=200)
race()

screen.exitonclick()