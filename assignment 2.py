Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# ====================================
# Assignment - Questions 1 to 5
# ====================================

# ================================
# Question 1: Vehicle Hierarchy
# ================================

class Vehicle:
    def start_engine(self):
        print("Starting the generic vehicle engine...")

class Car(Vehicle):
    def start_engine(self):
        print("Starting the car engine with a key or push button...")

class Bike(Vehicle):
    def start_engine(self):
        print("Starting the bike engine with a kick or electric start...")
... 
... # Demo
... print("\n--- Question 1 Demo ---")
... v = Vehicle()
... c = Car()
... b = Bike()
... v.start_engine()
... c.start_engine()
... b.start_engine()
... 
... 
... # ================================
... # Question 2: Polymorphism with Shapes
... # ================================
... import math
... 
... class Shape:
...     def calculate_area(self):
...         raise NotImplementedError("Subclasses must implement calculate_area")
... 
... class Circle(Shape):
...     def __init__(self, radius):
...         self.radius = radius
... 
...     def calculate_area(self):
...         return math.pi * self.radius ** 2
... 
... class Rectangle(Shape):
...     def __init__(self, width, height):
...         self.width = width
...         self.height = height
... 
...     def calculate_area(self):
...         return self.width * self.height
... 
... def total_area(shapes):
...     return sum(shape.calculate_area() for shape in shapes)
... 
... # Demo
... print("\n--- Question 2 Demo ---")
shapes = [Circle(5), Rectangle(4, 6)]
print("Total area:", total_area(shapes))


# ================================
# Question 3: Using super()
# ================================

class ShapeWithConstructor:
    def __init__(self):
        print("Shape constructor called.")

    def calculate_area(self):
        print("Base shape area calculation (does nothing).")

class RectangleWithSuper(ShapeWithConstructor):
    def __init__(self, width, height):
        super().__init__()  # call base class constructor
        self.width = width
        self.height = height

    def calculate_area(self):
        super().calculate_area()  # still calls base (does nothing here)
        area = self.width * self.height
        print(f"Rectangle area: {area}")
        return area

# Demo
print("\n--- Question 3 Demo ---")
rect = RectangleWithSuper(5, 3)
rect.calculate_area()


# ================================
# Question 4: Duck Typing (process_sound)
# ================================

class Dog:
    def make_sound(self):
        print("Woof woof!")

class Cat:
    def make_sound(self):
        print("Meow")

def process_sound(sound_object):
    sound_object.make_sound()

# Demo
print("\n--- Question 4 Demo ---")
dog = Dog()
cat = Cat()
process_sound(dog)  # Woof woof!
process_sound(cat)  # Meow


# ================================
# Question 5: Abstract Base Classes
# ================================
from abc import ABC, abstractmethod

class FileHandler(ABC):
    @abstractmethod
    def read(self):
        pass

    @abstractmethod
    def write(self, data):
        pass

class TextFileHandler(FileHandler):
    def read(self):
        print("Reading text from file...")
        return "This is some text"

    def write(self, data):
        print(f"Writing text to file: {data}")

class BinaryFileHandler(FileHandler):
    def read(self):
        print("Reading binary data from file...")

    def write(self, data):
        print("Writing binary data to file")
