import turtle
import random

# Set up the screen
screen = turtle.Screen()
screen.setup(width=600, height=400)
screen.title("Turtle Race")

# Ask user for their bet
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? Enter a color:")

# Colors and starting positions for the turtles
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
y_positions = [-100, -60, -20, 20, 60, 100]
turtles = []

# Create turtles
for index in range(6):
    new_turtle = turtle.Turtle(shape="turtle")
    new_turtle.penup()
    new_turtle.color(colors[index])
    new_turtle.goto(x=-280, y=y_positions[index])
    turtles.append(new_turtle)

# Draw the finish line
finish_line = turtle.Turtle()
finish_line.hideturtle()
finish_line.heading()
finish_line.goto(250, 120)
finish_line.pendown()
finish_line.right(90)
finish_line.forward(240)
finish_line.write("Finish Line", align="center")
race_on = False
# Start the race
if user_bet:
    race_on = True

while race_on:
    for t in turtles:
        if t.xcor() > 230:  # Check if a turtle has crossed the finish line
            race_on = False
            winning_color = t.pencolor()
            if winning_color == user_bet:
                print(f"Congratulations! The {winning_color} turtle won the race!")
            else:
                print(f"Sorry, regenerate you lost. The {winning_color} turtle won the race.")
            break
        distance = random.randint(0, 10)
        t.forward(distance)

screen.exitonclick()
