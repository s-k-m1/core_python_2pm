"""   
        Arguments:
            # The value which is passed inside the function when we call it is known as arguments.

            # We can pass any number of arguments in function call.


            Types of Arguments:
            1. positional Arguments.
            2. Keyword argumement.
            3. Default argument.
            4. Arbitrary argument

         Arbitary Argument: [length-variable argument]

            #Arbitary argument allows a function to accept any number of argument(values).

            #If we do not know how many number arguments(values) are passed into the function,
            then we use arbitary argument.

            Types of Arbitary Arguments:
            a. Positional arbitary argument.
            b. Keyword arbitary argument.



==========================   Default Arguments==============================
        # parameter that also have default value.
        # if value(argument) is passed than that argument is stored in parameter, otherwise use default value.

        #default values are always written in last

#example:
def display(name,age,address, college= "NCIT", mssg = "Hello How are you"):
    print(f"Student Name = {name}")
    print(f"Student Age = {age}")
    print(f"Student Address = {address}")
    print(f"Student College = {college}")
    print(f"Student Message = {mssg}")

# display("Saroj", 21, "Mahottari")
# display("Saroj", 21, "Mahottari","EXCEL")
# display("Saroj", 21, "Mahottari","EXCEL", "This is Skm From Sajha Info Tech")

display(name="Saroj", age=21, address="Mahottari", college="EXCEL")

"""