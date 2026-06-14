# student = {
#     "name" : "saroj",
#     1 : "id1",
#     55.55 : "weight", #tree_height
#     "age" : 25,
#     "gender" : "Male",
#     "marks" : [20,40,60,80,[2,4,6]],
    
# }

# 1.============keys================
# it gives all the key inside dictonary.
# print(student.keys())     #Output: dict_keys(['name', 1, 55.55, 'age', 'gender', 'marks'])


# #2.============ values===============
# #it gives all the values inside the dictonary.
# print(student.values())     #OutPut: dict_values(['saroj', 'id1', 'weight', 25, 'Male', [20, 40, 60, 80, [2, 4, 6]]])




#3.============ items========================
# it gives the key- value pairs in a tuple form and separated with comma(,).
# print(student.items())




#4.=============get========================
#it access the key- value using get method(function).
# print(student["age"])   #Output: 25
# print(student.get("name")) #Output: saroj
# print(student.get("address", "Word not found")) #it gives none if key is not found
# print(student["address", "Word not found"])   #it throws the error if key is not found 



#5.============== update====================
#it updates the values of  respected key if found, if not found then it will add the key and value at the end of dictonary.
#Syntax:
# varNmae.update({key:value})


# student["name"] = "krishna"
# print(student)

# student.update({"name": "sushil"})
# print(student)

# student.update({"adress": "koteshwor"})
# print(student)




#6.=================clear====================
#it removes all the key-value pair inside the dictonary and make it empty.
# student.clear()
# print(student) #Output: {}





#7.================ setDefault===============
#if the key is found then it show its default value, if not found then it add extra key value pair
# student.setdefault("address")
# print(student)

# student = {
#     "name" : "saroj",
#     1 : "id1",
#     55.55 : "weight",
#     "age" : 25,
#     "gender" : "Male",
#     "marks" : [20,40,60,80,[2,4,6]],

    
# }

#8.=============== pop=====================
#it removes the key and value with the reference of key
# student.pop("name")
# print(student)


#9.============== popitems===================
# it removes the last key-vlue pair.
# student.popitem()
# print(student)       #Output: {1: 'id1', 55.55: 'weight', 'age': 25, 'gender': 'Male'}

student = {
    "name" : "saroj",
    1 : "id1",
    55.55 : "weight",
    "age" : 25,
    "gender" : "Male",
    "marks" : (20,40,60)
    
}

# print(student.get("marks"))
# text = student.get("marks")
# print(text)
# text = list(student.get("marks"))
# text.append(50)
# print(text)
# student["marks"] = tuple(text)
# print(student)
# print(student.get("marks"))



# a = [5,4]
# print(tuple(a))

