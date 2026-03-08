import turtle

screen = turtle.Screen()
screen.bgcolor("gold") 

artist = turtle.Turtle()
artist.color("darkblue")
artist.pensize(5)      
artist.speed(2)        

for i in range(4):
    artist.forward(100)  
    artist.right(90)     

turtle.done()