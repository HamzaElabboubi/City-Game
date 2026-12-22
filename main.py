from turtle import Turtle,Screen
from logic import is_exist

is_exist("hello")

screen = Screen()
screen.title("US State Game")
img = "blank_states_img.gif"


screen.addshape(img)
turtl  = Turtle()
def get_mouse_click_coor(x, y):
    print(f"Clicked at: {x}, {y}")


screen.onclick(get_mouse_click_coor)
turtl.shape(img)


answer = screen.textinput(title="Guess a state", prompt="What's a state's name?")
print(answer)

screen.mainloop()















#screen.exitonclick()