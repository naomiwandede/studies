#This is a process of converting a value of data type to another e.g  from string to integer
#from integer to float or even boolean.Its done explicitly or implicitly.
#Explicit typecasting
name = "Bro"
age = 21
gpa =  1.9
student = True

print(type(name)) 
print(type(age))
print(type(gpa))
print(type(student))

age = float(age)
print(age)
print(type(age))

gpa = int(gpa)
print(gpa)
print (type(gpa))

student = str(student)
print(student)
print(type(student))

age = bool (21)
print(age)
print(type(age))

#Implicit typecasting
x = 2
y = 2.0
x = x / y
print(x)
#x wich now a flaot of 1.0