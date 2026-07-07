# # Create a simple login system.
# user_name = "saroj"
# password = "@3skm"

# usr = input("Enter Your Username:")
# psw = input("Enter Your password")

# if usr == user_name and psw == password:
#     print("Login Successful")
# else:
#     print("Invalid username or password")

# ============= using while loops =======================
# user_name = "saroj"
# password = "@3skm"
# attempt = 1
# while attempt <= 3 :
#     usr = input("Enter Your Username:")
#     psw = input("Enter Your password")
    
#     if usr == user_name and psw == password:
#         print("Login Successful")
#         break
#     elif usr != user_name and psw != password:
#         print("Invalid Username or Password")
#         attempt += 1
# if attempt > 3:
#     print("Account Locked")



# ==============using FOR loop===================

correct_username = "saroj"
correct_password = "1234"

for attempt in range(1, 4):
    username = input("Enter your Username: ")
    password = input("Enter Your Password: ")
    
    if username == correct_username and password == correct_password:
        print("Login Successful")
        break 
        
    else:
        print("Invalid username or password:")
        print("Attempt Lefts: ", 3 - attempt)
    
    if attempt == 3:
        print("Incorrect username or Password")
        print("Account Locked")


       
    
        
        

    

 