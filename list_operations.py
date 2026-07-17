list_of_integers = [17, 5, 6, 89, 32] # initial list of integers 

print(list_of_integers) # print origial list without sorting

print(sorted(list_of_integers)) # print list sorted using sorted function

list_of_integers.sort() # sort original list using sort method
print(list_of_integers) # print list sorted by sort method

list_of_integers.append(15) # added a new element to list
print(list_of_integers) # print new list with added element

list_of_integers.remove(32) # Delete element by value
print(list_of_integers) # print new list after deletion

list_of_integers.reverse() # reverse the order of the modified list
print(list_of_integers) # print reversed list.