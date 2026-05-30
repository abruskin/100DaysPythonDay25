import turtle


import pandas

from errors import Errors
from label import Label
from scoreboard import Scoreboard

screen = turtle.Screen()
screen.title("U.S. states game")
image="./blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)
game_is_on=False
difficulty_level_is_set = False
scoreboard = Scoreboard()

data=pandas.read_csv("./50_states.csv")
errors = Errors()
while not difficulty_level_is_set:
    set_difficult_level = screen.textinput(title="Set difficulty level to start the game", prompt="Easy, Medium, Hard, or Insane?").lower()
    if set_difficult_level == "easy":
        errors.set_max_errors(25)
        difficulty_level_is_set = True
        game_is_on = True
        errors.update_error_count()
    elif set_difficult_level == "medium":
        errors.set_max_errors(10)
        difficulty_level_is_set = True
        game_is_on = True
        errors.update_error_count()
    elif set_difficult_level == "hard":
        errors.set_max_errors(5)
        difficulty_level_is_set = True
        game_is_on = True
        errors.update_error_count()
    elif set_difficult_level == "insane":
        errors.set_max_errors(5)
        difficulty_level_is_set = True
        game_is_on = True
        errors.update_error_count()

guessed_states=[]
states = data.state.tolist()
while game_is_on:
    answer_state = screen.textinput(title="Guess the state", prompt="name a state:")

    # normalize answer_state formatting
    answer_state= answer_state.strip()
    answer_state = answer_state.lower()
    answer_state = answer_state.title()


    if answer_state in states:
        answer_state_data = data[data.state==answer_state]
        answer_state_x = answer_state_data.x.iloc[0]
        answer_state_y = answer_state_data.y.iloc[0]
        new_label=Label(answer_state, answer_state_x, answer_state_y)
        scoreboard.increase_score()
        scoreboard.update_scoreboard()
        guessed_states.append(answer_state)
    elif answer_state == "Exit":
        game_is_on = False
        difficulty_level_is_set = False
        break
    else:
        errors.increase_errors()
        errors.update_error_count()
    if scoreboard.current_score == 50:
        game_is_on=False
        scoreboard.result_win()
        difficulty_level_is_set = False
    elif errors.errors == errors.max_errors:
        game_is_on=False
        errors.result_loss()
        difficulty_level_is_set = False

#save missing states to csv for 'study' purposes
print(guessed_states)
missed_states = states.copy()
for state in guessed_states:
    if state in missed_states:
        missed_states.remove(state)
print(missed_states)
output = pandas.DataFrame(missed_states)
output.to_csv("./missed_states")



turtle.mainloop()
# screen.exitonclick()