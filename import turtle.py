import turtle

myusername = "Noor"
mypassword = "1260"
i = 3

while i > 0:
    username = input("Enter a username: ")
    password = input("Enter a password: ")

    if myusername == username and mypassword == password:
        print("True - Access granted")

        t = turtle.Turtle()
        t.speed(4)
        t.width(4)

        t.penup()
        t.goto(-70, -80)
        t.pendown()
        t.fillcolor("gold")
        t.begin_fill()
        for _ in range(2):
            t.forward(140)
            t.left(90)
            t.forward(110)
            t.left(90)
        t.end_fill()

        t.penup()
        t.goto(-40, 30)
        t.setheading(0)
        t.pendown()
        t.left(90)
        t.forward(30)
        t.circle(40, 180)
        t.forward(30)

        t.penup()
        t.goto(0, -25)
        t.setheading(0)
        t.pendown()
        t.fillcolor("black")
        t.begin_fill()
        t.circle(8)
        t.end_fill()

        t.hideturtle()
        turtle.done()
        break

    else:
        i -= 1
        if i > 0:
            print(f"Wrong! {i} tries left")
        else:
            print("No access")

            t = turtle.Turtle()
            t.speed(4)
            t.width(4)

            t.penup()
            t.goto(-120, -60)
            t.pendown()
            t.fillcolor("black")
            t.begin_fill()
            for _ in range(2):
                t.forward(240)
                t.left(90)
                t.forward(120)
                t.left(90)
            t.end_fill()

            t.penup()
            t.goto(0, -15)
            t.color("red")
            t.pendown()
            t.write(
                "GAME OVER",
                align="center",
                font=("Arial", 24, "bold")
            )

            t.hideturtle()
            turtle.done()