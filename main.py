from geometry.circle import Circle
from geometry.triangle import Triangle

if __name__ == "__main__":
    c = Circle(5)
    print("Circle area:", c.area())

    t = Triangle(3, 4, 5)
    print("Triangle area:", t.area())
    print("Is right triangle?", t.is_right_triangle())
