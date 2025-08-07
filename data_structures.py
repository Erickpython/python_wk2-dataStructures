# creating an empty list (my_list)
my_list = []

# appending items in the list 10,20,30,40
my_list.append (10)
my_list.append (20)
my_list.append (30)
my_list.append (40)

print (my_list)

# appending 15 in the second position of the list 
my_list.insert (1, 15)

print (my_list)
# creating another list 50,60,70 and extending to the first list 
new_list = [50, 60, 70]
my_list.extend(new_list)
print (my_list)

# removing the last element from the list 
my_list.pop (-1)

print (my_list)

# sorting the list into ascending order 
my_list.sort(reverse=False)

print (my_list)

# finding and printing the index of value 30 in my_list
index_of_30 = my_list.index(30)

print (f"The index of 30 in my_list is: {index_of_30}")

