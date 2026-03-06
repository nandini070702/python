#syntax
print("Hello, World!")

if 5 > 2:
    print("Five is greater than two!")  

#variables
age = 24        #integer
height = 5.6    #float  
name = "Nandini" #string
print(age)
print(name)
print(height)

#data types
x = 5           #integer
y = 3.14        #float
z = "Hello"     #string
a = True        #boolean    
print(type(x))
print(type(y))
print(type(z))
print(type(a))

c = 2 + 3j                #complex number
print(type(c))
print(c.real)
print(c.imag) 


numbers = [1, 2, 3, 4]    #list []
names = ["A", "B", "C"]
print(type(numbers))
print(names)

numbers = [1, 2, 3]
numbers.append(4)      # Add single element
numbers.extend([5,6])  # Add multiple elements
numbers.insert(1, 100) # Insert at index (0,1,2,...)
print(numbers)

numbers = [1, 2, 3, 4, 5]

numbers.remove(3)   # Remove by value
numbers.pop()       # Remove last
numbers.pop(1)      # Remove by index
del numbers[0]      # Delete using del

print(numbers)

point = (10, 20)          #tuple ()
colors = ("red", "green", "blue")
print(type(point))
print(colors)


user = {                   #dictionary {}
    "name": "Nandini",
    "age": 24,
    "is_active": True
}
print(type(user))
print(user["name"])
print(user["age"])


numbers = {1, 2, 3, 4}    #set {}
print(numbers)  

numbers.add(5)           #adding and removing elements from a set
numbers.remove(2)
print(numbers)

a = {1, 2, 3}
b = {3, 4, 5}             #set operations
print(a.union(b))
print(a.intersection(b))

is_logged_in = True         #boolean variable
is_admin = False

print(type(is_logged_in))
 
if is_logged_in:
    print("Welcomee.")


#logical operators

age = 20
has_id = True
if age >= 18 and has_id:
    print("Entry allowed")
else:
    print("Entry denied")


temperature = 35
if temperature > 30 or temperature < 0:
    print("Extreme weather")


x = 5
if not x > 10:
    print("x is not greater than 10")


#error handling
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero") #logical error
except Exception as e:
    print("An error occurred:", e)  #general exception handling
  

  
try:
    num = int(input("Enter number: "))
    result = 100 / num
except ValueError:
    print("Invalid input")
except ZeroDivisionError:
    print("Division by zero not allowed")
else:                #else block
    print("Result:", result)
finally:                 #finally block
    print("Program finished")  

