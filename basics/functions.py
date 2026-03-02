def greet():
    print("Hello, welcome!")
greet()

#with parameters
def greet(name):
    print("Hello", name)
greet("Nandini")

#with return value
def add(a, b):
    return a + b
result = add(10, 5)
print(result)

#multiple parameters and return value
def calculate(a, b):
    sum_value = a + b
    product = a * b
    return sum_value, product

result = calculate(4, 5)
print(result)

#arguments and keyword arguments
def student(name, age):
    print(name, age)

student("Aman", 20)     #positional arguments
student(age=22, name="Nandini")    #keyword arguments

#default parameters
def greet(name="Guest"):
    print("Hello", name)

greet()
greet("Riya")



#scope 
def test():
    x = 10     #local variable
    print(x)

test()


x = 5     #global variable

def show():
    print(x)

show()



                 #lambda function

#regular function
def square(x):
    return x * x

numbers = [1, 2, 3, 4]
result = list(map(square, numbers))
print(result)

#lambda
numbers = [1, 2, 3, 4]
result = list(map(lambda x: x * x, numbers))
print(result)

predictions = [0.2, 0.8, 0.6, 0.1]
labels = list(map(lambda x: "Spam" if x > 0.5 else "Not Spam", predictions))
print(labels)

numbers = [1, 2, 3, 4, 5, 6]      #filter even numbers using lambda

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)

#sorted with lambda
students = [
    {"name": "Aman", "marks": 85},
    {"name": "Riya", "marks": 92},
    {"name": "Kabir", "marks": 78}
]

sorted_students = sorted(students, key=lambda x: x["name"])

print(sorted_students)


#recursion
'''syntax
def function_name(parameters):
    if base_condition:
        return value
    else:
        return function_name(smaller_input)'''

#factorial using recursion
def factorial(n):
    if n == 1:              # Base case
        return 1
    else:
        return n * factorial(n - 1)  # Recursive call

print(factorial(5))

#fibonacci  
def fibonacci(n):
    if n <= 1:         # Base case
        return n
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)

print(fibonacci(6))