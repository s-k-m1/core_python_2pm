"""
============================== Class and Object ==============================
========================= Class ==============================
# Class is a blue print/templates  for creating an object.

# Class is a user defined data types that consists(contains) properties(attributes) and methods.
for example:
Human being is class, name, age, height, weight, hair color, skin color,etc. of Human is attributes(properties), and 
the action performed by Human(eg: eating, writing, driking, walking, running,etc.) are the methods.

# Class is used to represent real world things.
for example:
Laptop ===> We create class named "Laptop" to represent laptops.
Student ==> We create class named "Student" to represent students.
Cow ==> We create class named "Cow" to represent cows.


obj_name = Laptop()


# we use "class" keyword infront of class name to create a class.

========================= Object ==============================
#Object is an instance of a class.

#In simple words, object is a real thing(entity) which is created from  the class(blueprint).

Syntax of class and object:

class ClassName:
    #properties (attributes)
    #methods

#create object
objName = ClassName()

"""
# =========================example:1===============================
# class Student:
#     #constructor(special method)
#     def __init__(self, name, age, address):
#         print("Hello")
#         print(f"Student name = {name}")
#         print(f"Student Age = {age}")
#         print(f"Student Address = {address}")
       

# #create an object of Student
# s1 = Student("Saroj", 21, "Kathmandu")   #Here, Student==> constructor in our mind, it is automatically called when we create an object





# #===================================Exammple-2====================================
# class Saroj:
#     #methods
#     def show(self):
#         print("I am show method..")
    
#     def display(self,name):
#         print(name)
#         print("I and display method..")

# _name = "saroj"  #protected
# __balance = 10000 #private
# age = 12

# #create object of Saroj
# d = Saroj()    
# d.show()
# d.display("saroj")
    
# Note: Object is created by calling the class.


# tomorrow : enscapsulation


# =======
class Account:
    username = "saroj"
    __password = "12345"

    def login(self, uname , psw):
        if uname == self.username and psw == self.__password:
            print("Login Successful!")
        else:
            print("Invalid Username or Password")

obj = Account()

u = input("Enter Username: ")
p = input("Enter Password: ")

obj.login(u, p)

