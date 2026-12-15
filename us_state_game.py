import turtle,pandas
t = turtle.Turtle()

screen = turtle.Screen()
screen.title("us state game")
image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

data = pandas.read_csv("50_states.csv")
# here data.state work and print only name of state
all_state = data.state.to_list()
guess_state=[]

while len(guess_state) <= 50:
    # title() case is use, capitilise first letters it does not matter you write all upper case or all lower case or half lower, half upper
    answer_state = screen.textinput(f"{len(guess_state)}/50 state name","guess the state name").title()

    if answer_state == "Exit":
        break
    if answer_state in all_state:
        guess_state.append((answer_state))
        t.penup()
        t.hideturtle()
        state_data = data[data.state == answer_state]
        # i want to know, the state_data type()
        t.goto(state_data.x.item(), state_data.y.item())
        t.write(state_data.state.item())





screen.exitonclick()




