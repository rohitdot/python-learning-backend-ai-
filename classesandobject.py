'''Q1. Create a College class.
- Class attribute: college name.
- Instance attributes: student name and USN.
- Create 2 students.
- Display their details.'''

'''solution'''

class College:
    college_name="JSSATEB"
    def __init__(self , student_name , usn):
        self.student_name = student_name
        self.usn = usn
    def display(self):
        print(f"THE NAME OF THE STUDENT IS {self.student_name} , usn : {self.usn} , college name ; {self.college_name} ")

s1=College("rohit " , "1js25cs147" )
s1.display()
s2=College("sanjana " , "1js25cs159" )
s2.display()

'''Q2. Create a LibraryBook class.

Requirements:
- Attributes: title, author, price.
- Constructor to initialize attributes.
- Method to display book details.
- Method to apply a discount.
- Create at least three book objects.'''

'''solution'''

class LibraryBook:

    #class constructor
    def __init__(self,title, author, price):
        self.title=title
        self.author=author
        self.price=price

    #method to display book details
    def display(self):
        print(f"TITLE : {self.title}\nAUTHOR : {self.author}\nPRICE : {self.price}")

    #method to apply discount on a book
    def disc(self):
        self.discount=int(input("ENTER DISCOUNT PERCECNTAGE : "))
        self.price=self.price-self.discount
        print(f"THE PRICE AFTER DISCOUNT IS {self.price}")

b1=LibraryBook("onepiece","oda",180)
b2=LibraryBook("horimiya","hero",155)
b3=LibraryBook("bleach","kubo",180)

b1.display()
b1.disc()

b2.display()

b3.display()