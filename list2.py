#count
#This is counting the occurance of the items in a list
#the commnad used here is .count
subjects = ["math","English","Kiswahili" "English"]
x = subjects.count("English")
print(x)

#.Index
#used to know the indext of an item in a list
fruits = [3,4, 55, 64, 32, 16, 32]
x = fruits.index(32)
print(x)

vegetables = ["sukuma","cabbage", "Spinach", "carrot", "Broccoli", "Tomato", "Spinach",]
x = vegetables.index("Spinach",4)
print(x)

#.sort()
#this method is used to sort out list of an items in ascending order
#one can also command it on how to sort the items in alist(s)
#you can also sort it alphabetically
#sort inn ascending order
sciences = ["Chemistry", "Biology", "Physics"]
sciences.sort()
print(sciences)
#Sort the list in descending order:
#this can be done by .sort(reverse=True)
sciences = ["Biology","Physics", "Chemistry"]
sciences.sort(reverse=True)
print(sciences)

#.max()-this fuction is used to weight the value of an item in a list or rather to look at what which item has highest value.
#If the values are strings, an alphabetically comparison is done.
y = max(40,20,89)
print(y)

names = max("Wandede","Kevin", "Letting" "Edwin",)
print (names)

#.min() this is used to return the item with the lowet value in a list
names = min("Kevin","Akoth", "Letting",)
print(names)

y = min(40,20,89)
print(y)

#.copy()- this command returns the copy of a specified list
vegetables = ["sukuma","cabbage"," Spinach","carrot","Broccoli","Tomato"]
y = vegetables.copy()
print(y)

#Join Two Lists- this is used to join or  or concatenate, two lists in python, monstly use the + operator to  connect.
subjects1 = ["English","Swahili"]
subjects2 = ["Chemistry","Biology","Math"]
subjects3 = subjects1+subjects2
print(subjects3)

# the two  list of items can also be joined by appending all the items from subjects2 into subjescts1, one by one:
subjects1 = ["English","Swahili"]
subjects2 = ["Chemistry","Biology","Math"]

 # use the extend() method
subjects1 = ["English","Swahili"]
subjects2 = ["Chemistry","Biology","Math"]
subjects1.extend(subjects2)
print(subjects1)

