"""
1. Write a function to find the cube of a number.
2. Write a function to check whether a number is even or odd.
3. Write a function to find the largest of two numbers.
4. Write a function to deposit money into a bank account.
5. Write a function to withdrawn money into a bank account.   
6. if the per unit price of electricity bill is 12 then calculate the total price of 56 unit.
7. Write a Python program using three user-defined functions to:
    Deposit money
    Withdraw money
    Display the current balance
    
"""
        
    
# balance = 5000

# def deposit(amount):
#     global balance
#     balance += amount
#     print("Deposit Successful")
#     print("Current Balance =", balance)

# def withdraw(amount):
#     global balance
#     if amount <= balance:
#         balance -= amount
#         print("Withdrawal Successful")
#     else:
#         print("Insufficient Balance")

# def display():
#     print("Available Balance =", balance)

# deposit(2000)
# withdraw(1500)
# display()





"""

Question 1: Library Fine Calculator

A library charges fines for overdue books.

Write a Python function calculate_fine(days_late) that applies the following rules:

First 5 days: Rs. 2 per day
Next 5 days: Rs. 5 per day
More than 10 days: Rs. 10 per day for the remaining days
The function should return the total fine.





Question 2: Age Eligibility Checker Using Lambda function.

A company wants to check whether a candidate is eligible to apply for a job.

Write a lambda function that accepts a candidate's age and returns:

"Eligible" if the age is 18 or above.
"Not Eligible" otherwise.

Example
Input:
Age = 20

Output:
Eligible

"""



# def reverse_string(text):
#     if len(text) == 0:        
#         return text
#     else:
#         return reverse_string(text[1:]) + text[0]   

# text = input("Enter a string: ")

# print("Reversed String:", reverse_string(text))





check_eligibility = lambda age: "Eligible" if age >= 18 else "Not Eligible"

age = int(input("Enter your age: "))

result = check_eligibility(age)

print("Result:", result)


#1. Bank Withdrawal Create a function withdraw(balance, amount) that allows withdrawal only if the balance is sufficient.1
#2. Shopping Discount (Lambda) Use a lambda function to apply a 15% discount if the purchase amount is Rs. 1000 or more.

"""
3. Employee Salary
Write a function salary(basic) that calculates:
HRA = 20% of basic
DA = 10% of basic
Return the total salary.


5.Electricity Bill

Write a function bill(units):
First 100 units → Rs. 5/unit
Next 100 units → Rs. 8/unit
Above 200 units → Rs. 10/unit
"""