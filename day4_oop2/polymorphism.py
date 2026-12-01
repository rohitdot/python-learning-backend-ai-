#POLYMORPHISM
'''---> Polymorphism is a concept in object-oriented programming (OOP) that allows objects of different
 classes to be treated the same.
 
 ---> Polymorphism enables you to use a single interface to represent different underlying classes. In 
 Python, polymorphism is achieved primarily through duck typing, but you can also implement it through 
 inheritance and method overriding.'''


#POLYMORPHISM THROUGH DUCK TYPING:

class Duck:
    def swim(self):
        print("duck is swimming")

class penguin:
    def swim(self):
        print("penguin is swimming")

birds=[Duck(),penguin()]

for bird in birds:
    bird.swim()

#POLYMORPHISM USING INHERITANCE AND METHOD OVERRIDING IN PYTHON:

class animal:
    def speak(self):
            print("animal is speaking")

class dog(animal):
     def speak(self):
          print("dog is speaking")

class cat(animal):
     def speak(self):
          print("cat is speaking")

animals=[dog(),cat()]

for anima1 in animals:
     anima1.speak()

#Practice set

'''1. Create Dog, Cat and Cow classes with a common sound() method.
2. Create a parent class Shape and override area() in Circle and Rectangle.
3. Create Payment classes for UPI, Card and Cash with a common pay() method.
4. Create different classes with the same display() method and call it using a common function.
5. Implement duck typing using two unrelated classes with a common method.'''


#1
class Dog:
     def sound(self):
          print("DOG MAKES SOUND WOFF WOOF!!")

class Cat:
     def sound(self):
            print("CAT MAKES SOUND MEOW MEOW!!")

class Cow:
     def sound(self):
          print("COW MAKES SOUND MOO MOO!!")

animals=[Dog(),Cat(),Cow()]

for animal in animals :
     animal.sound()

#2
class shape:
     def __init__(self , length , width):
          self.length=length
          self.width=width

     def area(self):
          return self.length*self.width

class circle(shape):
     def __init__(self, radius):
          self.radius=radius

     def area(self):
          return 3.14*(self.radius)**2

class rectangle(shape):
     pass

shapes=[circle(4),rectangle(2,3)]

for Shape in shapes:
     print(Shape.area())

#3
class UPI:
     def __init__(self , balance , debit):
          self.balance=balance
          self.debit=debit
          
     def pay(self):
          self.balance-=self.debit
          print(f"RUPEES {self.debit} HAS BEEN DEBITED FROM YOUR ACCOUNT")
          print(f"CURRENT BALANCE : {self.balance} \nPAYMENT DONE THROUGH UPI\n ")

class Card:
     def __init__(self , balance , debit):
          self.balance=balance
          self.debit=debit
          
     def pay(self):
          self.balance-=self.debit
          print(f"RUPEES {self.debit} HAS BEEN DEBITED FROM YOUR ACCOUNT")
          print(f"CURRENT BALANCE : {self.balance} \nPAYMENT DONE THROUGH Card\n ")

class cash:
     def __init__(self , balance , debit):
          self.balance=balance
          self.debit=debit
     
     def pay(self):
          self.balance-=self.debit
          print(f"{self.debit} done")

payments=[UPI(2000,200),Card(2000,308),cash(4000,213)]

for payment in payments:
     payment.pay()


#4
class name:
     def __init__(self,name):
          self.name=name
     
     def display(self):
          print(f"My name is {self.name}") 

class age:
     def __init__(self,age):
          self.age=age

     def display(self):
          print(f"I AM {self.age} YEARS OLD")

def fun_call(x):
     for a in x:
          a.display()

info=[name("rohit") , age(19)]

fun_call(info)
     
#5
class Duck:
    def swim(self):
        print("duck is swimming")

class penguin:
    def swim(self):
        print("penguin is swimming")

birds=[Duck(),penguin()]

for bird in birds:
    bird.swim()

    
     
          
          