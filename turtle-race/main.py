from turtle import Turtle, Screen
import random

screen = Screen()
is_race_on = False
colors = ["red", "coral","green", "blue", "purple"]
coordinates = [0, 60, 120, -60, -120]

race_turtles = []

for _ in range(5):
    new_turtle = Turtle()
    race_turtles.append(Turtle())

screen.setup(width=500, height=400)

for racer in race_turtles:
    racer.penup()
    color = random.choice(colors)
    racer.color(color)
    colors.remove(color)
    racer.shape("turtle")
    coordinate = random.choice(coordinates)
    racer.goto(-230, coordinate)
    coordinates.remove(coordinate)

user_bet = screen.textinput(title="Make a bet: ", prompt="Which turtle will win the race? Enter a color: ")

if user_bet:
    is_race_on = True

while is_race_on:
    for racer in race_turtles:
        distance = random.randint(0,10)
        racer.forward(distance)
        if racer.xcor() > 230:
            winning_color = racer.pencolor()
            if winning_color == user_bet:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You lose. The {winning_color} turtle is the winner!")
            is_race_on = False

screen.exitonclick()







