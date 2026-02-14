import turtle

def draw_cat():
    # Создаем экран
    screen = turtle.Screen()
    screen.bgcolor("white")

    # Создаем черепашку
    cat = turtle.Turtle()
    cat.color("black")
    cat.pensize(3)

    # Голова
    cat.fillcolor("gray")
    cat.begin_fill()
    cat.circle(50)
    cat.end_fill()

    # Уши
    cat.penup()
    cat.goto(-50, 50)
    cat.pendown()
    cat.fillcolor("gray")
    cat.begin_fill()
    cat.goto(-80, 100)
    cat.goto(-30, 70)
    cat.end_fill()

    cat.penup()
    cat.goto(50, 50)
    cat.pendown()
    cat.fillcolor("gray")
    cat.begin_fill()
    cat.goto(80, 100)
    cat.goto(30, 70)
    cat.end_fill()

    # Глаза
    cat.penup()
    cat.goto(-20, 20)
    cat.pendown()
    cat.fillcolor("white")
    cat.begin_fill()
    cat.circle(10)
    cat.end_fill()

    cat.penup()
    cat.goto(20, 20)
    cat.pendown()
    cat.fillcolor("white")
    cat.begin_fill()
    cat.circle(10)
    cat.end_fill()

    # Зрачки
    cat.penup()
    cat.goto(-20, 25)
    cat.pendown()
    cat.fillcolor("black")
    cat.begin_fill()
    cat.circle(5)
    cat.end_fill()

    cat.penup()
    cat.goto(20, 25)
    cat.pendown()
    cat.fillcolor("black")
    cat.begin_fill()
    cat.circle(5)
    cat.end_fill()

    # Нос
    cat.penup()
    cat.goto(0, 10)
    cat.pendown()
    cat.fillcolor("pink")
    cat.begin_fill()
    cat.circle(5)
    cat.end_fill()

    # Улыбка
    cat.penup()
    cat.goto(-20, -10)
    cat.pendown()
    cat.right(90)
    cat.circle(20, 180)

    # Завершение
    cat.hideturtle()
    screen.mainloop()

draw_cat()