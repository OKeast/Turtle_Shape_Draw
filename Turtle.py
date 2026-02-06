import turtle

class Shape:
    def draw(self, tur):
        raise NotImplementedError

class Triangle(Shape):
    def draw(self, tur):
        tur.color("black")
        tur.pendown()
        for i in range (3):
            tur.forward(100)
            tur.left(120)
        tur.penup()
        tur.forward(120)

class FullTriangle(Triangle):
    def draw(self, tur):
        tur.color("red") 
        tur.pendown()
        tur.begin_fill()
        for i in range(3):
            tur.forward(100)
            tur.left(120)
        tur.end_fill()
        tur.penup()
        tur.forward(120)


class Square(Shape):

    def draw(self, tur):
        tur.color("blue")
        tur.pendown()
        for i in range(4):
            tur.forward(100)
            tur.left(90)
        tur.penup()
        tur.forward(120)

class FullSquare(Square):

    def draw(self, tur):
        tur.color("green")
        tur.pendown()
        tur.begin_fill()
        for i in range(4):
            tur.forward(100)
            tur.left(90)
        tur.end_fill()
        tur.penup()
        tur.forward(120)

class Circle(Shape):
    def draw(self, tur):
        tur.forward(45)
        tur.color("yellow")
        tur.pendown()
        for i in range(60):
            tur.forward(5)
            tur.left(6)
        tur.penup()
        tur.forward(71)

class FullCircle(Circle):
    def draw(self, tur):
        tur.forward(50)
        tur.color("purple")
        tur.pendown()
        tur.begin_fill()
        for i in range(60):
            tur.forward(5)
            tur.left(6)
        tur.end_fill()
        tur.penup()
        tur.forward(71)

class DottedTriangle(Triangle):
    def draw(self, tur):
        tur.color("blue")
        tur.pendown()
        for i in range (3):
            tur.pendown()
            for i in range (5):
                tur.forward(10)
                tur.penup()
                tur.forward(10)
                tur.pendown()
            tur.left(120)
        tur.penup()
        tur.forward(120)

class DottedSquare(Square):
    def draw(self, tur):
        tur.color("blue")
        for i in range(4):
            tur.pendown()
            for i in range(5):
                tur.forward(10)
                tur.penup()
                tur.forward(10)
                tur.pendown()
            tur.left(90)
        tur.penup()
        tur.forward(120)

class DottedCircle(Circle):
    def draw(self, tur):
        tur.forward(45)
        tur.color("orange")
        tur.pendown()
        for i in range(30):
            tur.forward(5)
            tur.penup()
            tur.left(6)
            tur.forward(5)
            tur.pendown()
            tur.left(6)
        tur.penup()
        tur.forward(71)

class interpreter():


    def __init__(self):
        self.tur = turtle.Turtle()     
        self.tur.penup()
        self.tur.goto(-300,100)
        print(self.tur.position())
        self.t = Triangle()
        self.T = FullTriangle()
        self.s = Square()
        self.S = FullSquare()
        self.c = Circle()
        self.C = FullCircle()
        self.D = DottedTriangle()
        self.d = DottedSquare()
        self.O = DottedCircle()

    def interpret(self):

        with open('Shape.txt', 'r') as f:
            lines = f.readlines()
            rowindex = 0
            print(lines)
        while rowindex < len(lines):
            row = lines[rowindex]

            for char in row:
                if char == "t":
                    self.t.draw(self.tur)
                    print(char)
                elif char == "T":
                    self.T.draw(self.tur)
                    print(char)        
                elif char == "s":
                    self.s.draw(self.tur)
                    print(char)
                elif char == "S":
                    self.S.draw(self.tur)
                    print(char)
                elif char == "c":
                    self.c.draw(self.tur)
                    print(char)
                elif char == "C":
                    self.C.draw(self.tur)
                    print(char)
                elif char == "D":
                    self.D.draw(self.tur)
                    print(char)
                elif char == "d":
                    self.d.draw(self.tur)
                    print(char)
                elif char == "O":
                    self.O.draw(self.tur)
                    print(char)
            self.tur.goto(-300, self.tur.ycor()-150)
            rowindex = rowindex + 1
            print(char)

        self.tur.screen.exitonclick()
