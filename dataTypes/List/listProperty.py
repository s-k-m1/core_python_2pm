#1. concatination property(+): it joins the two lists.
# lst1 = [10,50,60]
# lst2 = ["saroj", "rabi", "krishna", "sushil"]
# txt = lst1 + lst2
# print(txt)      #[10, 50, 60, 'saroj', 'rabi', 'krishna', 'sushil']


#2.indexing: it accesss the list element by using index number.
# lst1 = [10,50,60]
# print(lst1[1])

"""


#3.slicing:
 process of accessing the parts(portions) of sequence data type(string,list,tuple,etc.)
        syntax:
        varName[start_index:end_index:step]   

        Note: 
        # end_index value is not included.
        # By default, step = 1
"""
# lst1 = [10,50,60,"saroj","55.5"]
# print(lst1[1:4])    # Output: [50, 60, 'saroj']


#optional:

#nested list: the list inside list is known as nested list.
# lst1 = [10,50,60,"saroj","55.5"]
# lst2 = ["A","B"]
# result = lst1 + [lst2]
# print(result)


# output:[10,50,60,"saroj","55.5",["A","B"]]