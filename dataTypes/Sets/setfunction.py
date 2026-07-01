#1.===========add()==================
#it adds the element inside the set.

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}
# myset.add("shyam")
# print(myset)
# myset1.add(5)
# print(myset1)


#2.============ update()==============
#it update the set value by providing another set.

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}

# myset.update({"saroj"})
# print(myset)
# myset.update(myset1)    
# print(myset)


#3.===============remove()=============
#it removes the elements inside the set

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}
# myset.remove(55.5)  #Output: {1, 'Sita', 'ram'}
# myset.remove("saroj")   # KeyError: 'saroj'   (set ma data nahuda error aauxa)
# print(myset)

#4.==================discard()==========
#it also remove the element but it doesn,t throw error while element not found inside the set.
# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}
# myset.discard("ram")
# myset.discard("Sita")
# myset1.discard("apple")
# print(myset)
# print(myset1)

#5.=================pop()===============
#it rmoves any value  ramdomly from the set.

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}
# myset.pop()
# print(myset)




#6.=================clear()=============
#it removes all the elements inside the set

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {"Orange", "apple"}
# myset.clear()
# print(myset)


#7.===============union()==================
#it contains all the elements inside two sets.

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {1,55.5,"Orange", "apple"}  
# print(myset.union(myset1))          #Output: {1, 'apple', 'Sita', 'ram', 55.5, 'Orange'}
# print(myset | myset1)    #(|) or operator.   #Output:{1, 'apple', 'Sita', 'ram', 55.5, 'Orange'}



#8.============= intersection================
#it contain only common elements from two sets.

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {1,55.5,"Orange", "apple"}  
# print(myset.intersection(myset1))  #Output: {1, 55.5}
# print(myset & myset1)               #Output: {1, 55.5}

#9. ==================Difference============
#if two set are given then first difference from other(second). so it contain only first set element and removes all the value inside set 2  

# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {1,55.5,"Orange", "apple"} 
# print(myset.difference(myset1))   #  {'Sita', 'ram'}
# print(myset - myset1)


# 10.=============symmetric Difference====================
# myset = {1, 55.5,"ram", "Sita"}
# myset1 = {1,55.5,"Orange", "apple"} 
# print(myset.symmetric_difference(myset1))  #Output:{'apple', 'Sita', 'ram', 'Orange'}    #(AUB)-(A∩B)
