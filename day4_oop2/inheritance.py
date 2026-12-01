'''    Python Inheritance
    
    --->Inheritance allows us to define a class that inherits all the methods and properties from another class.

Parent class is the class being inherited from, also called base class.

Child class is the class that inherits from another class, also called derived class.'''

#CREATE A PARENT CLASS
class person:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname

    def printname(self):
        print(f"{self.fname}-{self.lname}")

x=person("rohit","shah")
x.printname()

#CREATE A STUDENT CLASS
class student(person):
    pass

x=student("sanjana","naik")
x.printname()

#CREATING A CHILD CLASS WITH CONSTRUCTOR
class child(person):
    def __init__(self, fname, lname):
        person.__init__(self,fname,lname) 

'''we are using person.init cuz if we dont the child class wont inherit the parent class 
functions and method it will override it'''

#CREATING A CHILD CLASS USING super() METHOD
class son(person):
    def __init__(self, fname, lname):
        super().__init__(fname, lname)

'''super method is used to inherit the properties of the parent class without calling 
the parent class'''

#ADDING PROPERTIES AND METHODS
class mybabe(person):
    def __init__(self, fname, lname,birthyear):
        super().__init__(fname, lname)

        self.birthyear=birthyear
    def printname(self):
        print(f"{self.fname} {self.lname} born on {self.birthyear}")

x=mybabe("sanjana","naik",2007)
x.printname()



#SINGLE LEVEL INHERITANCE
'''---> Single inheritance in Python is a feature of object-oriented programming where
 a single child class (subclass) inherits attributes and methods from a single parent 
 class (superclass)'''

# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name} is eating.")

# Child class inheriting from Animal
class Dog(Animal):
    def bark(self):
        print(f"{self.name} says woof!")

# Creating an instance of the child class
my_dog = Dog("Buddy")

# Accessing methods from both Parent and Child classes
my_dog.eat()   
my_dog.bark()  



#PYTHON MULTIPLE INHERITANCE 

'''--->A class can be derived from more than one superclass in Python. This is called 
multiple inheritance.For example, a class Bat is derived from superclasses Mammal and WingedAnimal. 
It makes sense because bat is a mammal as well as a winged animal.'''

class mammal:
    def mammalINfo(self):

        print("MAMMALS LAY EGGS")
    

class wingedAnimals:
    def waINfo(self):

        print("WINGED ANIMALS CAN FLY")

class bat(mammal,wingedAnimals):
    pass

b1=bat()

b1.mammalINfo()

b1.waINfo()

#PYTHON MULTI LEVEL INHERITANCE

'''--->In Python, not only can we derive a class from the superclass but you can also derive a class 
from the derived class. This form of inheritance is known as multilevel inheritance.'''

class Superclass:
    def Super_method(self):
        print("SUPER CLASS METHOD CALLED")

class definedclass1(Superclass):
    def defined_method1(self):
        print("DEFINED CLASSS 1 METHOD CALLED")

class definedclass2(definedclass1):
    def defined_method2(self):
        print("DEFINED CLASSS 2 METHOD CALLED")

x=definedclass2()
x.Super_method()
x.defined_method1()
x.defined_method2()

# HIERARCHICAL INHERITANCE

'''--->Hierarchical Inheritance is a type of inheritance in which a single base class is inherited by 
multiple derived classes. In this scenario, each derived class shares common attributes and methods from
the same base class, forming a hierarchy of classes.'''

class animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        pass

class dog(animal):
    def speak(self):
        print(f"{self.name} says woff woof!!")

class cat(animal):
    def speak(self):
        print(f"{self.name} says meow meoww!")

dog=dog("buddy")
cat=cat("whispers")

dog.speak()
cat.speak()

#SUPER METHOD

'''--->super() is a built-in function that gives a child class access to methods and properties of its parent 
(or sibling) class'''

class quadrilateral:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def parameter(self):
        print(f"THE PARAMETER OF THIS QUADRILATERAL IS {(2*self.length)+(2*self.width)}")

    def area(self):
        print(f"THE AREA OF THE QUAADRILATERAL IS {self.length*self.width}")

class rectangle(quadrilateral):
    def __init__(self, length, width):
        super().__init__(length, width)

class square(quadrilateral):
    def __init__(self, side):
        super().__init__(side,side)

print("--- Testing Quadrilateral ---")
q1 = quadrilateral(10, 5)
q1.parameter() 
q1.area()       

print("\n--- Testing Rectangle ---")
r1 = rectangle(8, 4)
r1.parameter()  
r1.area()       

print("\n--- Testing Square ---")
s1 = square(6)
s1.parameter()  
s1.area()      
