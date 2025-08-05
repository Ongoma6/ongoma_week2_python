#list manipulation
#empty my_list

my_list=[]
print(my_list)

#append()
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
print(my_list)

#insert 15 to my_list at the 2nd position
my_list.insert(1, 15)
print(my_list)

#extend list with another list
my_list.extend([50,60,70])
print(my_list)

#removing last number from the list
my_list.remove(70)
print(my_list)

#sorting in ascending order
my_list.sort()
print(my_list)

#indexing of value_30
index_30=my_list.index(30)
print(index_30)
