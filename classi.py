
#In pythoon tutto è un oggetto !

# creare classi ci permette di cerare nuovi oggeti!
import math
import turtle
class Punto():
    # costruttore
    def __init__(self,x,y): # self è come this  in java
        #attributo  sono tutti pubblici 
        self.x = x
        self.y = y

    def __str__(self):
        #deve ritornare una stringa 
        return f"({self.x},{self.y})" # come il to string in java 
    
    def distanza_originale(self):
        return math.sqrt(self.x**2 + self.y**2)
    
    def scambia_coordinate(self):
        #questo metodo ritorna un nuovo punto con x e y 
        return Punto(self.y, self.x)
    def disegna(self):
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.pendown()
        turtle.circle(1)
        turtle.mainloop()
        #questo metodo retituisce la distanza tra il punto e altro 
        #altro è un istanza di un altro punto
    def distanza(self,altro):
        return math.sqrt((self.x - altro.x)**2 + (self.y - altro.y)**2)


def main():
    a = Punto(1,2)#istanza di un punto di cordinate 
    print(a)
    b = a.scambia_coordinate()
    print(b)
    print(f"il punto dista {a.distanza_originale():.2f} dall'origine")
    a.disegna()
    turtle.mainloop()

if __name__ == "__main__":
    main()
#In pythoon tutto è un oggetto !

# creare classi ci permette di cerare nuovi oggeti!
import math
import turtle
class Punto():
    # costruttore
    def __init__(self,x,y): # self è come this  in java
        #attributo  sono tutti pubblici 
        self.x = x
        self.y = y

    def __str__(self):
        #deve ritornare una stringa 
        return f"({self.x},{self.y})" # come il to string in java 
    
    def distanza_originale(self):
        return math.sqrt(self.x**2 + self.y**2)
    
    def scambia_coordinate(self):
        #questo metodo ritorna un nuovo punto con x e y 
        return Punto(self.y, self.x)
    def disegna(self):
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.pendown()
        turtle.circle(1)
        turtle.mainloop()
        #questo metodo retituisce la distanza tra il punto e altro 
        #altro è un istanza di un altro punto
    def distanza(self,altro):
        return math.sqrt((self.x - altro.x)**2 + (self.y - altro.y)**2)


def main():
    a = Punto(1,2)#istanza di un punto di cordinate 
    print(a)
    b = a.scambia_coordinate()
    print(b)
    print(f"il punto dista {a.distanza_originale():.2f} dall'origine")
    a.disegna()
    turtle.mainloop()

if __name__ == "__main__":

    main()