"""
    tuple:
        collection of data(elements or data items) which is immutable, ordered, and allow duplicate elements.
        Tuple is generally created by small bracket () but it is optional, and elements of tuple are seperated by comma.
        for example:
        subjects= ("English", "Math", "Science", "Physics", "Chemistry")
        
        for example 
        a = 5,

        We can store different types of data together in a  tuple.
        for example:
        details = (1,"Saroj", 26, "60.55", "Kathmandu", True)

"""

#============creating of tuple ============
# mytuple = ()
# mytuple = tuple()
# print(mytuple)


#==immutability check==============
# details = (1,"Saroj", 26, "60.55", "Kathmandu", True)
# details[2] = "skm"
# print(details)  # we cannot change value in tuple. it throws 'tuple' object does not support item assignment' error.

#=======concatination(+) property ==================
fruits = ("apple", "orange", "Pineapple")
colors = ("red", "orange", "yellow")
text = fruits + colors
# print(fruits + colors) #('apple', 'orange', 'Pineapple', 'red', 'orange', 'yellow')
# print(text)  #('apple', 'orange', 'Pineapple', 'red', 'orange', 'yellow')

#2. ACccess value of tuple by using index
# print(fruits[2])  #Pineapple

#3. ================slicing=========================
#syntax:
# varname[start: end: step]
# print(fruits[1])


comboo = ('apple', 'orange', 'Pineapple', 'red', 'orange', 'yellow', 'ram', 'gita')
#'orange', 'yellow', 'ram',
# ram


#==============methods(functions) in tuple==================
# 1.count():
#example:
# comboo = ('apple', 'orange', 'Pineapple', 'red', 'orange', 'yellow', 'ram', 'gita')
# print(comboo.count("orange")) # 2


#2. index():
# it gives the index of searched or provided data.
# print(comboo.index("orange"))


#==========swapping Variable============
# a = "apple"
# b = "orange"

# khali = a
# a = b
# b = khali
# print("a is :", a)
# print("b is :", b)
# print(f"a is {a}")
# print(f"b is {b}")
# print(f"a is {a} \nb is {b}")


#==========unpacked tuple:==============
#Assign the values of tuple in different variable in a single statement respectively.
# a,b,c  = (2,1,5)
# print(a)
# print(b)
# print(c)

# a,b,*c  = (2,1,5,4) # *variable takes all the values remaining in the tuple in the form of list.
# print(a)
# print(b)
# print(c)