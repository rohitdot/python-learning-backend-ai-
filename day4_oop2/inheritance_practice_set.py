#PRACTICE SET

'''1. Create a Person class with name and age. Create a Student class that inherits from it.
2. Create an Employee class and a Manager class. Add department information to Manager.
3. Create multilevel inheritance: Vehicle → Car → ElectricCar.
4. Create multiple inheritance using Camera and Phone as parent classes and Smartphone as the child.
5. Override a parent method in a child class.
6. Use super() to call the parent constructor.'''

#SOLUTIONS

#1
class person:
   
    def __init__(self,name,age):
        
        self.name=name
        self.age=age

class student(person):
    pass

s1=student("rohit",19)
print(s1.name)
print(s1.age)

#2
class employee:
    def __init__(self,jobid,name):
        self.jobid=jobid
        self.name=name

class manager(employee):
    def __init__(self, jobid, name,dept):
        super().__init__(jobid, name)
        self.dept=dept

m1=manager(12,"rohit","management")
e1=employee(1,"rixi")

print(m1.name,m1.jobid,m1.dept)
print(e1.name,e1.jobid)

#3
class Vehicle:
    def __init__(self, speed, oil=None, electricity=None):
        self.speed = speed
        self.oil = oil
        self.electricity = electricity

    def display(self):
        print(f"speed : {self.speed} , oil : {self.oil} , electricity : {self.electricity}")


class Car(Vehicle):
    def __init__(self, speed, oil):
        super().__init__(speed, oil=oil)
        self.petrol = oil


class ElectricCar(Vehicle):
    def __init__(self, speed, electricity):
        super().__init__(speed, electricity=electricity)
        self.watts = electricity


c1 = Car(120, "petrol 100")
e2 = ElectricCar(70, "4k watts")

c1.display()
e2.display()

#4
class camera:
    def __init__(self,lens,megapixels):
        self.lens=lens
        self.megapixels=megapixels

    def display(self):
        print(f"lens : {self.lens} , megapixels : {self.megapixels}mp")

class phone:
    def __init__(self,ram,storage):
        self.ram=ram
        self.storage=storage

    def specs(self):
        print(f"ram : {self.ram } gb , storage : {self.storage} gb")

class smartphone(camera,phone):
    def __init__(self, lens, megapixels , ram , storage):
        camera.__init__(self ,lens, megapixels)
        phone.__init__(self , ram , storage)


sony=camera("wide lens",500)
nokia=phone(2, 50)
pixel=smartphone("extra wide",100, 16 , 512)

print("----sony----")
sony.display()

print("----nokia----")
nokia.specs()

print("----pixel----")
pixel.display()
pixel.specs()

#5
class parent:
    def __init__(self , name , age):
        self.name = name
        self.age = age

    def display(self):
        print(f"name : {self.name} , age {self.age}")

class child(parent):
    def __init__(self, name, age , std):
        super().__init__(name, age)
        self.std=std

    def display(self):
        print(f"name : {self.name} , age {self.age} , class : {self.std}")


p1=parent("oda" , 99)

son=child("luffy",19,12)

son.display()

p1.display()


#6
class dad:
    def __init__(self,name):
        self.name=name
class son(dad):
    def __init__(self,name):
        super().__init__(name)
        