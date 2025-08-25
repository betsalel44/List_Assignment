#create a list
my_list = []

#adding elements to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

#insertion of value at the second postion
my_list[1] = 15

#creating another_list
another_list = [50,60,70]

#extension of my_list
my_list.extend(another_list)

#removing the last element
del my_list[-1]

#sort in ascending order
my_list.sort()

#finding and printing the index of a value
index_30 = my_list.index(30)
print(index_30)

#printing the list
print(my_list)