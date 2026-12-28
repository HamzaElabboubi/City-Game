from turtle import Turtle,Screen
from move_text import t
import pandas


screen = Screen()
screen.title("US State Game")
img = "blank_states_img.gif"


screen.addshape(img)
turtl  = Turtle()
def get_mouse_click_coor(x, y):
    print(f"Clicked at: {x}, {y}")


screen.onclick(get_mouse_click_coor)
turtl.shape(img)

data = pandas.read_csv("50_states.csv")
all_state = data.state.to_list()

guess=[]

while len(guess)<50:
    answer = screen.textinput(title=f"{len(guess)}/50 Guess a state", prompt="What's a state's name?").title()
   

    if answer == "Exit":
       missing_state = []
       for state in all_state:
           if state not in guess:
               missing_state.append(state)
       new_data = pandas.DataFrame(missing_state)
       new_data.to_csv("missing state.csv")
       break
        
    
    if answer in all_state and answer not in guess:
        guess.append(answer)
        state_data = data[data.state == answer]
        t.goto(state_data["x"].item(),state_data["y"].item())
        t.write(answer)
        print(guess)
    



screen.mainloop()















#screen.exitonclick()