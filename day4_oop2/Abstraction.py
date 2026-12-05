#ABSTRACTION
'''--> Abstraction in Python is the object-oriented programming (OOP) concept of hiding complex 
internal implementation details and exposing only the essential features or interfaces to the user'''

#interfaces
'''---> In object-oriented programming (OOP), an interface describes the methods a class must 
implement to play a specific role.

---> Interfaces define methods that are typically abstract, which means that the interface 
declares them, but doesn’t implement them.

---> Python doesn’t have an interface keyword like Java or Go, or a close equivalent like C++’s 
pure virtual classes. Instead, it offers two techniques for modeling interfaces:

1) Inheritance-based interfaces with abstract base classes (ABCs)
2) Structural subtyping interfaces with protocols'''

#INHERITANCE-BASED INTERFACES WITH ABSTRACT BASE CLASSES (ABCS)
'''---> The abc module in Python’s standard library gives you several tools for working with 
abstract base classes (ABCs) and modeling inheritance-based interfaces. ABCs were Python’s first 
formal interface mechanism, and they’re built on inheritance.'''

#Defining an ABC-Based Interface
'''---> An ABC declares abstract methods using the @abstractmethod decorator from the abc module. Any 
subclass must implement every abstract method. Otherwise, Python raises an error the moment you try 
to instantiate the subclass.

---> you cannot create ojects of the absrtact base class (ABC) '''

'''Here’s that interface modeled as an ABC:'''

from abc import ABC , abstractmethod

# 1. The Rulebook (Interface) 
class Animal(ABC):

    @abstractmethod
    def make_sound(self):

        pass # No code here—just the rule that this method MUST exist


# 2. Following the rules (Works!)
class Dog(Animal):

    def make_sound(self):
        return "woof woof!!"
    
#Not following the rules
'''class Fish(Animal):

    pass'''

dog=Dog()
print(dog.make_sound())

# nemo=Fish() # TypeError: Can't instantiate abstract class Fish...

#MULTIPLE ABSTRACT METHODS

class computer(ABC):

    def __init__(self,name):
        super().__init__()
        self.name=name

    @abstractmethod
    def process(self):
        pass

    @abstractmethod
    def play_games(self):
        pass

    def make_worksheet(self):
        print(f"{self.name} is making the worksheet")


class laptop(computer):

    def process(self):
        print("processing...")

    def play_games(self):
        print("opening a game...")

my_laptop = laptop("MacBook")
my_laptop.process()
my_laptop.play_games()
my_laptop.make_worksheet()

# Practical implementation
'''Build a payment system:
- Abstract class: Payment
- Abstract method: process_payment()
- Child classes: UPI, Card, Cash
- Each child implements its own payment logic.'''

class Payment(ABC):

    @abstractmethod
    def process_payment(self,amount):
        pass

class UPI(Payment):

    def process_payment(self,amount):
        print(f"rupees : {amount} paid through UPI")

class Card(Payment):

    def process_payment(self,amount):
        print(f"rupees : {amount} debited from your card")


class Cash(Payment):

    def process_payment(self,amount):
        print(f"rupees {amount} done")


upi = UPI()
card = Card()
cash = Cash()

upi.process_payment(500)
card.process_payment(1000)
cash.process_payment(200)



'''Create a Shape Calculator using abstraction.

Requirements:
1. Create an abstract class Shape.
2. Add two abstract methods: area() and perimeter().
3. Create Circle and Rectangle child classes.
4. Implement both methods in each child class.
5. Create objects and calculate their area and perimeter.
Use:
- Circle: radius = 7
- Rectangle: length = 10, breadth = 5
- Pi = 3.14'''
        

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

    @abstractmethod
    def perimeter(self):
        pass

class Rectangle(Shape):
    
    def __init__(self):
        
        self.length=10
        self.width=5

    def area(self):
        return f"area of the rectangle : {self.length*self.width}"

    def perimeter(self):
        return f"perimeter of the rectangle : {2*(self.length+self.width)}"

class Circle(Shape):

    def __init__(self):
         
        self.pi=3.14
        self.radius=7

    def area(self):
        return f"the area of the circle : {self.pi*(self.radius**2)}"

    def perimeter(self):
        return f"the perimeter of the circle : {2*self.pi*self.radius}"

shapes=[Rectangle(),Circle()]

for shape in shapes:
    print(shape.area())
    print(shape.perimeter())





