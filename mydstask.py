#Create a file called mydstask.py and attempt the below questions:
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
#Print KES
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
#Print 560
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
print(my_ds[2])
# print math
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
print(my_ds[3][1])

#In the dictionary with the key currency, add another key “amount” with value 90
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "KES"}], 987, (76,"John")]
my_ds[3][2]['name']='Kevin'

my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "USD"}], 987, (76,"John")]
print(my_ds[3][2])
my_ds[3][2]["amount"]= 90
print(my_ds)
#Reverse  987 to 789 without using an inbuilt -method or Assigning 789 manually.
#Hint: Strings can be reversed using [::]
my_ds = [23, "Jane", (560), ["Lesson", "Maths", {"currency" : "USD"}], 987, (76,"John")]
print(type(my_ds[4]))
my_ds[4] = str(my_ds[4])
print(type(my_ds[4]))
my_ds[4] = my_ds[4][::-1]
my_ds[4] = int(my_ds[4]) 
print(my_ds[4])

print(my_ds)

fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
new_fruits = list(fruits)
print(new_fruits)
print(type(new_fruits))
new_fruits.remove("banana")
new_fruits.remove("banana")
new_fruits.remove("banana")
print(new_fruits)

#
tuple_fruits = tuple (new_fruits)


                                                                            