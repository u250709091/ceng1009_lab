# ------------ EXERCİSE 1 --------------- #

# def fizz_buzz(n):
#
#     for i in range(1, n+1):
#         if i % 3 == 0 and i % 5 == 0:
#             print("FizzBuzz")
#         elif i % 3 == 0:
#             print("Fizz")
#         elif i % 5 == 0:
#             print("Buzz")
#         else:
#             print(i)
#
# fizz_buzz(16)



# ------------ EXERCİSE 2 --------------- #


# def digit_sum(n):
#     total = 0
#     while n>0:
#         total = total + n % 10
#         n = n // 10
#         print(n)
#     return total
#
# print(digit_sum(1234))



# ------------ EXERCİSE 3 --------------- #


# def alternate_case(s):
#     result = ""
#     for i in range(len(s)):
#         if i % 2 == 0:
#             result = result + s[i].upper()
#         elif i % 2 == 1:
#             result = result + s[i].lower()
#     return result
#
# print(alternate_case("hello world"))


# ------------ EXERCİSE 4 --------------- #


# import turtle
#
# def draw_polygon(t, sides, length):
#     for i in range(sides):
#         t.forward(length)
#         t.left(360/sides)
#
# wn = turtle.Screen()
# wn.bgcolor("lightyellow")
# t = turtle.Turtle()
# t.pensize(3)
# colors = ["red", "darkgreen", "purple"]
#
# for i in range(3):
#     t.penup()
#     t.goto(-150 + i*120, -30)
#     t.pendown()
#     t.color(colors[i])
#     draw_polygon(t, i+3, 60)
#
#
# wn.exitonclick()



# ------------ EXERCİSE 5 --------------- #

# import turtle
#
# def filled_square(t, size, color):
#     t.fillcolor(color)
#     t.begin_fill()
#
#     for i in range(4):
#         t.forward(size)
#         t.left(360/4)
#
#     t.end_fill()
#
# wn = turtle.Screen()
# wn.bgcolor("lightyellow")
# t = turtle.Turtle()
# t.pensize(5)
#
# for i in range(5):
#     t.penup()
#     t.goto(-165 + i*70, -25)
#     t.pendown()
#
#     if i % 2 == 0:
#         filled_square(t, 50, "red")
#     else:
#         filled_square(t, 50, "purple")
#
# wn.exitonclick()


# ------------ EXERCİSE 6 --------------- #


# import turtle
#
# def draw_square(t, size):
#
#     for i in range(4):
#         t.forward(size)
#         t.left(90)
#
# wn = turtle.Screen()
# wn.bgcolor("lightyellow")
# t = turtle.Turtle()
# t.color("purple")
#
# for i in range(360):
#     draw_square(t, 80)
#     t.left(1)
#     t.speed(1000)
#
# wn.exitonclick()


# ------------ EXERCİSE 7 --------------- #

import turtle

def draw_square(t, size, filled):
    if  filled:
        t.begin_fill()
    for i in range(4):
        t.forward(size)
        t.left(90)

    if filled:
        t.end_fill()

wn = turtle.Screen()
wn.bgcolor("pink")
t = turtle.Turtle()
t.pensize(2)
t.color("purple")
size= 40

for row in range(6):
    for col in range(6):
        t.penup()
        t.goto(-120 + col*size , -120 + row *size)
        t.pendown()
        draw_square(t , size, (row+col) % 2 ==0)

wn.exitonclick()










