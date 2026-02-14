rom abc import ABC , abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area (self):
       pass
    @abstractmethod
    def perimeter(self):
       pass
class Circle(Shape):
        def _init_(self,radius):
          self.radius = radius
        def area(self):
          return math.pi*self.radius**2
        def _str_(self):
           return 2* math.pi*self.radius
        def _str_(self):
           return f"Circle (Radius:{self.radius})"
class Rectangle(Shape):
       def _init_(self,width,length):
          self.length=length
          self.width=width
       def area (self):
          return self.length*self.width
       def perimeter(self):
          return 2* (self.length*self.width)
       def _str_(self):
          return f"Rectangle(Length:{self.length},width:{self.width})"
class Triangle(Shape):
        def _init_(self, a, b, c):
             self.a = a
             self.b = b
             self.c = c
    
        def area(self):
            s = (self.a + self.b + self.c) / 2   # Heron's formula
            return (s * (s - self.a) * (s - self.b) * (s - self.c)) ** 0.5
    
        def perimeter(self):
            return self.a + self.b + self.c
    
        def _str_(self):
            return f"Triangle (Sides: {self.a}, {self.b}, {self.c})"

shapes = []

def add_circle():
    r = float(input("Enter radius: "))
    shapes.append(Circle(r))

def add_rectangle():
    l = float(input("Enter length: "))
    w = float(input("Enter width: "))
    shapes.append(Rectangle(l, w))

def add_triangle():
    a = float(input("Enter side a: "))
    b = float(input("Enter side b: "))
    c = float(input("Enter side c: "))

def view_shapes():
    if not shapes:
        print("\nNo shapes added yet.\n")
        return
    
    print("\n--- List of Shapes ---")
    for i, shape in enumerate(shapes, start=1):
        print(f"\n{i}. {shape}")
        print(f"   Area      : {shape.area():.2f}")
        print(f"   Perimeter : {shape.perimeter():.2f}")
    print()


# -------------------- Menu --------------------
while True:
    print("=== Shape Management System ===")
    print("1. Add Circle")
    print("2. Add Rectangle")
    print("3. Add Triangle")
    print("4. View Shapes")
    print("5. Exit")
    
    choice = input("Enter choice: ")
    
    if choice == '1':
        add_circle()
    elif choice == '2':
        add_rectangle()
    elif choice == '3':
        add_triangle()
    elif choice == '4':
        view_shapes()
    elif choice == '5':
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")