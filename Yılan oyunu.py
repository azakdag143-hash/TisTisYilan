import turtle
import random
ekran=turtle.Screen()
ekran.bgcolor("lightgreen")
ekran.setup(600,600)
ekran.tracer(0)

kalem=turtle.Turtle()
kalem.color("white")
kalem.pensize(20)
kalem.shape("square")
kalem.up()
kalem.direction="stop"


yem=turtle.Turtle()
yem.up()
yem.goto(0,100)
yem.color("red")
yem.pensize(20)
yem.shape("circle")

def yukari():
    if kalem.direction!="down":
        kalem.direction="up"
def asagi():
    if kalem.direction!="up":
        kalem.direction="down"
def sag():
    if kalem.direction!="left":
        kalem.direction="right"
def sol():
    if kalem.direction!="right":
        kalem.direction="left"
def hareket():
    x=kalem.xcor()
    y=kalem.ycor()
    if kalem.direction==("up"):
        kalem.goto(x,y+20)
    if kalem.direction==("down"):
        kalem.goto(x,y-20)
    if kalem.direction==("right"):
        kalem.goto(x+20,y)
    if kalem.direction==("left"):
        kalem.goto(x-20,y)
def oyun():
    puan=0
    hareket()
    if kalem.distance(yem)<20:
        x=random.randint(-300,300)
        y= random.randint(-300, 300)
        puan=puan+10
        yem.goto(x,y)
    ekran.update()
    ekran.ontimer(oyun,100)
    turtle.write(puan)

oyun()
ekran.listen()
ekran.onkeypress(yukari,"Up")
ekran.onkeypress(asagi,"Down")
ekran.onkeypress(sag,"Right")
ekran.onkeypress(sol,"Left")




turtle.done()


