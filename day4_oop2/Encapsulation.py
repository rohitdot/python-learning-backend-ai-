#ENCAPSULATION
'''---> Encapsulation in Python is an object-oriented programming (OOP) practice that bundles data (attributes) 
and the methods that operate on that data into a single unit—a class—while controlling how outside code accesses
or modifies them

---> Getter: A method that allows you to access an attribute in a given class

--->Setter: A method that allows you to set or mutate the value of an attribute in a class'''

#syntax to assign a private variable 
'''class demo:
    def __init__(self,name):
        self.__name=name
        
---> "__" 2 underscores are used to derive a prvate variable

---> this varibale can only be accessed inside the class you can't access it outside of the class '''

#EXAMPLE
class person:
    #constructor
    def __init__(self,name,age):
        self.__name=name
        self.__age=age

    def display(self):
        print(f"THE PERSON'S NAME IS {self.__name} AND THE AGE IS {self.__age}")


#object
person=person("rohit",19)

person.display()

#syntax to assign a protected variable
'''class demo:
    def __init__(self,name):
        self._name=name
        
---> "_" 1 underscore is used to derive a prvate variable

---> this varibale can be accessed in the whole program but u should only used it in the derived class'''

#EXAMPLE
class student:
    #constructor
    def __init__(self, name, age):
        self._name=name
        self._age=age

    def display(self):
        print(f"THE PERSON'S NAME IS {self._name} AND THE AGE IS {self._age}")   

student1=student("sanjana",19)     
student1.display()

#SETTER AND GETTER

class employee:
    def __init__(self,fname,lname):
        self.fname=fname
        self.lname=lname

    @property
    def full_name(self):
        if self.fname is None and self.lname is None:
            return None
        return f"{self.fname} {self.lname}"

    @property
    def email(self):
        if self.fname is None and self.lname is None:
            return None
        return f"{self.fname}.{self.lname}@gmail.com"
    

    @full_name.setter
    def full_name(self ,name):
        first , last = name.split(" ",1)
        self.first=first
        self.last=last

    @full_name.deleter
    def full_name(self):
        print("deleting name")

        self.fname=None
        self.lname=None

emp_1=employee("rohit","shah")

print(emp_1.full_name)
print(emp_1.email)

del emp_1.full_name
print(emp_1.full_name)

#PRACTICE SET

'''1. Create a BankAccount class with a private balance.
Implement deposit and withdrawal methods.
Prevent withdrawals exceeding the available balance.'''

class BankAccount:
    #constructor
    def __init__(self,balance):
        self.__balance=balance

    #deposit method
    def deposit(self,amount):
        self.__balance+=amount
        return self.__balance

    #withdrawal method
    def Withdrawal(self,withdrawal):
        if withdrawal>self.__balance:
            return f"withdrwal amount :{withdrawal} exceeds the balance : {self.__balance}"
        self.__balance-=withdrawal
        return self.__balance

acc1=BankAccount(2000)

print(acc1.deposit(200))

print(acc1.Withdrawal(3000))

print(acc1.Withdrawal(500))

'''2 . Create a Student class with a private marks attribute.
Use getter and setter methods to access and update marks
@property to validate a student's age before updating it.'''\

class Student:
    def __init__(self,marks,age):
        self.__marks=marks
        self.__age=age

    def get_marks(self):
        return self.__marks

    def set_marks(self,marks):
        if 0<=marks<=100:
            self.__marks=marks

        else:
            print("invalid marks")

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self,value):
        if 0<value<=100:
            self.__age=value

        else:
            print("invalid age")

s1 = Student(85, 19)

print(s1.get_marks())

s1.set_marks(95)
print(s1.get_marks())

print(s1.age)

s1.age = 20
print(s1.age)

s1.age = -5


    
