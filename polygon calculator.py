# Base Class (Parent Class)
class Polygon:
    def __init__(self):
        self._area = 0   # Encapsulation (protected variable)

    def calculate_area(self):
        pass   # This will be overridden (Polymorphism)

    def show_area(self):
        print("Area =", self._area)


# Rectangle Class
class Rectangle(Polygon):
    def __init__(self, length, width):
        super().__init__()
        self.length = length
        self.width = width

    def calculate_area(self):
        self._area = self.length * self.width


# Triangle Class
class Triangle(Polygon):
    def __init__(self, base, height):
        super().__init__()
        self.base = base
        self.height = height

    def calculate_area(self):
        self._area = 0.5 * self.base * self.height


# Square Class
class Square(Polygon):
    def __init__(self, side):
        super().__init__()
        self.side = side

    def calculate_area(self):
        self._area = self.side * self.side


# Main Program
print("Choose Shape:")
print("1. Rectangle")
print("2. Triangle")
print("3. Square")

choice = int(input("Enter choice: "))

if choice == 1:
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    shape = Rectangle(l, w)

elif choice == 2:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    shape = Triangle(b, h)

elif choice == 3:
    s = float(input("Enter side: "))
    shape = Square(s)

else:
    print("Invalid choice")
    exit()

# Polymorphism in action
shape.calculate_area()
shape.show_area()