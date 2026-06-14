
# ===============dictonary question=================
"""
1.	Create a dictionary with name, age, and city. Add a new key gpa.
2.	2. Create a dictionary and update the age from 22 to 23.
3.	Remove the city key from a dictionary.
4.	Take a key from the user and display its value using get().
5.	Add multiple new keys (email, phone) using update().
6.	Remove the last inserted item using popitem().
7.	Copy a dictionary and add a new key in the copied dictionary.
8.	Clear all records from a dictionary.
9.	Create a dictionary using fromkeys() with keys:
10.	Use setdefault() to add a faculty key if it does not exist
11.	Add a new student to a nested dictionary.
12.	Update Hari's age from 21 to 22.
13.	Remove student s1 from the nested dictionary.
14.	Add GPA to student s1.
15.	Display only the age of student s2.
16.	Replace Ram's name with Shyam.
17.	Add a new subject key inside student s1.
18.	Create an employee dictionary and:
Add salary 
Update salary 
Remove department
19. Create a product dictionary and:
•	Add stock 
•	Update price 
•	Delete category
20. Create a library dictionary and:
•	Add author 
•	Update book title 
•	Remove publication year
"""



student = {
    "name": "John",
    "age": 20
}
new_student = student.copy()
new_student["grade"] = "A"
print("Original Dictionary:", student)
print("Copied Dictionary:", new_student)