items = ("Monday","Tuesday", 12,False,100.78)
print(items)
print(type(items))

#accessing items in tuple
print(items[1])

#determine the no of value in a tupple-length
print(len(items))

#index method-Returns the postion of value in 
 
#1.How to update a tuple? - adding / removing / changing items in a tuple
#Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created but one can make it a list
#then play around it.
#example
subjects = ("Chemistry", "Physics", "Biology")
sciences = list(subjects)
sciences [2] = "Math"
subjects = tuple(sciences)
print (sciences)


#Add Items
#tuples are immutable, they do not have a built-in append() method, but there are other ways to add items to a tuple.
# Convert into a list, you can convert it into a list, add your item(s), and convert it back into a tuple.

numbers = (20,40, 60,80)
even_numbers = list(numbers)
even_numbers.append(10)
numbers = tuple(even_numbers)
print(numbers)

# Add tuple to a tuple
#Create a new tuple with the value, and add that tuple:
#example
subjects = ("Biologo", "Chemistry", "Physics")
languages = ("Eglish", "Kiswahili")
subjects += languages
print(subjects)
#When creating a tuple with only one item, remember to include a comma after the item, otherwise it will not be identified as a tuple.
#axmaple
subjects = ("Biologo", "Chemistry", "Physics")
languages = ("Eglish",)
subjects += languages
print(subjects)

#Remove Items
#Note: You cannot remove items in a tuple.
#Tuples are unchangeable, so you cannot remove items from it.
#example
names = ("naomi", "akoth", "wandede", "manu")
second_names = list(names)#converting to list
second_names.remove("manu")
names = tuple(second_names)
print(names)

#1. numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
numbers = (10,20,30,40,50)
numbers2 = (60,)
numbers += numbers2
print(numbers)

#Replace 30 with 35
numbers = (10,20,30,40,50)
numbers = list(numbers)
numbers[2] = 35
numbers = tuple(numbers)
print(numbers)

#2. values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
values = (15,5,30,25,10)

items = ("Monday","Tuesday",12,False,100.78,"Monday")
print(items)
print(type(items))
#accessin tupples in items
print(items[1])
print(items[-2])
#determining the value of an item in a tuple
print(len(items))
#index method - returns the position of a value
l = items.index(100.78)
k = items.index("Monday")
##count - returns the no of occurrences of an item in a tuple
no = items.count("Monday")
print(no)

fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
new_fruits = list(fruits)
print(new_fruits)
print(type(new_fruits))

new_fruits.remove("banana")
print(new_fruits)
new_fruits.sort()
print(new_fruits)
new_fruits.pop(1)


tuple_fruits = tuple(new_fruits)
print(tuple_fruits)
print(type(tuple_fruits))

names = ("Alice", "Bob", "Charlie", "David") 
new_names = list(names)
print(new_names)
tuple_names = tuple(new_names)
print(tuple_names)
print(type(tuple_names))

new_names.sort(reverse=True)
print(new_names)

