import turtle

import pandas

screen = turtle.Screen()
screen.title("U.S States")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
data = pandas.read_csv("50_states.csv")
is_game_on = 0
score = 0
while is_game_on<10:
 user_answer = screen.textinput(title=f"{score}/5 states correct", prompt="What's next state?")
 for  i in data['state']:
    if i == user_answer:
        go = turtle.Turtle()
        row_1 = data[data['state']==i]
        x_1 = row_1['x'].values[0]
        row_1 = data[data['state'] == i]
        y_1 = row_1['y'].values[0]
        go.penup()
        go.goto(x_1,y_1)
        go.hideturtle()
        score += 1
        go.write(arg=user_answer,align="center",font=("Arial", 10, "normal"))
        break
 is_game_on+=1
game = turtle.Turtle()
game.write(f"Score: {score}" , align="center", font=("Arial", 10, "normal"))
screen.exitonclick()