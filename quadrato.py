
#classe quadrato(lato,x,y,colore)
#x e y sono quelle in basso a sinistra 
# metodi: area perimetro disegno 
# nel main deve disegnare 100 quadri causali nella finestra casuali in tutto grandezza posizione e colore 
import turtle
import random



class Quadrato:
    def __init__(self, lato, x, y, colore):
        self.lato = lato
        self.x = x
        self.y = y
        self.colore = colore

    def area(self):
        return self.lato * self.lato

    def perimetro(self):
        return self.lato * 4

    def disegna(self, t):
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()

        t.color("black", self.colore)  # bordo nero, interno colorato
        t.begin_fill()

        for _ in range(4):
            t.forward(self.lato)
            t.left(90)

        t.end_fill()


def main():
    schermo = turtle.Screen()
    schermo.setup(800, 800)

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    colori = ["red", "blue", "green", "yellow", "purple", "orange", "cyan"]

    for _ in range(100):
        lato = random.randint(10, 100)
        x = random.randint(-350, 350)
        y = random.randint(-350, 350)
        colore = random.choice(colori)

        q = Quadrato(lato, x, y, colore)
        q.disegna(t)

    turtle.done()


if __name__ == "__main__":
    main()



#classe quadrato(lato,x,y,colore)
#x e y sono quelle in basso a sinistra 
# metodi: area perimetro disegno 
# nel main deve disegnare 100 quadri causali nella finestra casuali in tutto grandezza posizione e colore 
import turtle
import random



class Quadrato:
    def __init__(self, lato, x, y, colore):
        self.lato = lato
        self.x = x
        self.y = y
        self.colore = colore

    def area(self):
        return self.lato * self.lato

    def perimetro(self):
        return self.lato * 4

    def disegna(self, t):
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()

        t.color("black", self.colore)  # bordo nero, interno colorato
        t.begin_fill()

        for _ in range(4):
            t.forward(self.lato)
            t.left(90)

        t.end_fill()


def main():
    schermo = turtle.Screen()
    schermo.setup(800, 800)

    t = turtle.Turtle()
    t.speed(0)
    t.hideturtle()

    colori = ["red", "blue", "green", "yellow", "purple", "orange", "cyan"]

    for _ in range(100):
        lato = random.randint(10, 100)
        x = random.randint(-350, 350)
        y = random.randint(-350, 350)
        colore = random.choice(colori)

        q = Quadrato(lato, x, y, colore)
        q.disegna(t)

    turtle.done()


if __name__ == "__main__":
    main()

