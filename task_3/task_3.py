import math

class Figure:
    def area(self):
        pass
    
    def perimeter(self):
        pass
    
    def compare_area(self, other):
        if self.area() > other.area():
            return "больше"
        elif self.area() < other.area():
            return "меньше"
        return "равна"
    
    def compare_perimeter(self, other):
        if self.perimeter() > other.perimeter():
            return "больше"
        elif self.perimeter() < other.perimeter():
            return "меньше"
        return "равен"

class Square(Figure):
    def __init__(self, side):
        self.side = side
    
    def area(self):
        return self.side * self.side
    
    def perimeter(self):
        return 4 * self.side

class Rectangle(Figure):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        return self.width * self.height
    
    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        s = (self.a + self.b + self.c) / 2
        return (s * (s-self.a) * (s-self.b) * (s-self.c)) ** 0.5
    
    def perimeter(self):
        return self.a + self.b + self.c

class Circle(Figure):
    def __init__(self, r):
        self.r = r
    
    def area(self):
        return math.pi * self.r * self.r
    
    def perimeter(self):
        return 2 * math.pi * self.r
