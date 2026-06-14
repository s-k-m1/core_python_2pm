# 1. =====append(): Adds an element to the end of the list.====
#Syntax:
#varName.append(value)  # add garnuu parne value
# lst = ["apple", "orange", "car", "toyota"]
# print(lst)

#2. # remove(): it removes the elements(value) from the list.=====
#syntax:
# variableName.remove(Value)
#example:
# numList = [10,50,60,80,90,50,20,30]
# numList.remove(10)
# print(numList)


#3==pop():it remove the value by using index number.======
#varName.pop(indexNumber)
#example:
# numList = [10,50,60,80,90,50,20,30]
# numList.pop(2)
# print(numList)

# 4.========Extend():it add the one list value into the another extended list.
#example:1
# lst1 = [1,2,3]
# lst2 = [5,6,7]
# lst1.extend(lst2)
# print(lst1)
 
#example:2
# animal= ["cow","goat","dog"]
# plant = ["herbs", "shurbs"]
# plant.extend(animal)       
# print(plant)



#5. ====clear():It clears the List all Elements(Values).
# Syntax:
# varNmae.clear()
#example:
# numList = [10,50,60,80,90,50,20,30]
# numList.clear()
# print(numList)


#6. count():it counts the total number of counted(searched) value in the list.

# numList = [10,50,60,80,90,50,20,30,20,20,20,30]
# print(numList)
# print(numList.count(20))

#7.insert(): It keep the value in provided index number.
#syntax:
#varname.insert(indexNumber, value)

#example:
# numList = [10,50,60,80,90,50,20,30,20,20,20,30]
# numList.insert(1)
# print(numList)


#8.======sort():it arrange the element in acending order
# numList = [10,50,60,80,90,50,20,30,20,20,20,30]
# numList.sort()
# numList.sort(reverse=True)   # it arranged elements in descending order.
# print(numList)



#9. reverse():it reversed the List elements(values).
# numList = [10,50,60,80,90,50,20,30,20,20,20,30]
# # numList.reverse()
# numList.reverse()
# print(numList)


#10.Copy(): It duplicates the given list 
# numList = [10,50,60,80,90,50,20,30,20,20,20,30]
# numList.copy()
# print(numList)


#11. ========min()===============
numList = [10,50,60,80,90,50,20,30,20,20,20,30]
print(min(numList))


#12. ===========max()=======================
numList = [10,50,60,80,90,50,20,30,20,20,20,30]
txt = max(numList)
print(txt)


#13.=========sum()=======================
numList = [10,50,60]
print(sum(numList))