#list comprehension
numbers = [1, 2, 3, 4, 5]
squared = [x * x for x in numbers]
print(squared)  
even_numbers = [x for x in numbers if x % 2 == 0]
print(even_numbers)  

#dictionary comprehension
squared_dict = {x: x * x for x in numbers}
print(squared_dict)
even_dict = {x: x for x in numbers if x % 2 == 0}
print(even_dict)

#set comprehension
squared_set = {x * x for x in numbers}
print(squared_set)
even_set = {x for x in numbers if x % 2 == 0}
print(even_set) 

#matrix comprehension
users = [
    {"name": "Aman", "active": True},
    {"name": "Riya", "active": False},
    {"name": "Kabir", "active": True}
]
active_users = [user["name"] for user in users if user["active"]]
print(active_users)



#decorators
def my_decorator(func):
    def wrapper():
        print("Before function runs")
        func()
        print("After function runs")
    return wrapper


#decorator with arguments
def my_decorator(func):      #decorator function that takes a function as an argument
    def wrapper(a, b):
        print("Before execution")
        result = func(a, b)     
        print("After execution")
        return result
    return wrapper     

@my_decorator     
def add(x, y):
    return x + y
print(add(5, 3))


#execute time deorator
import time
def timer(func):
    def wrapper(*args, **kwargs):    #wrapper function that accepts any number of arguments and keyword arguments
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("Execution time:", end - start)

        return result
    return wrapper

@timer
def slow_function():
    time.sleep(2)
    print("Function finished")

slow_function()

#inbuilt decorators 1
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b
    @staticmethod
    def multiply(a, b):
        return a * b

print(MathUtils.add(5, 3))
print(MathUtils.multiply(4, 6))

#inbuilt decorators 2
class Student:

    school_name = "ABC School"

    def __init__(self, name):
        self.name = name
    @classmethod
    def change_school(cls, new_name):
        cls.school_name = new_name

print(Student.school_name)
Student.change_school("XYZ School")
print(Student.school_name)

#inbuilt decorators 3
class Person:
    def __init__(self, name):
        self._name = name
    @property
    def name(self):
        return self._name
p = Person("Nandini")
print(p.name)

#generators
def count_up_to(n):
    count = 1
    while count <= n:
        yield count
        count += 1

for num in count_up_to(5):
    print(num)  

#using next() with generators
def numbers():
    yield 10      #yield allows the function to return a value and pause its execution, resuming from the same point when next() is called again
    yield 20
    yield 30

g = numbers()

print(next(g))
print(next(g))
print(next(g))

#generator with fibonacci sequence
def fibonacci(limit):
    a, b = 0, 1

    for _ in range(limit):
        yield a
        a, b = b, a + b

for num in fibonacci(10):
    print(num)

#Converting Iterable to Iterator
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

#mutiprocessing
from multiprocessing import Process
import time

def print_numbers():

    for i in range(5):
        print(i)
        time.sleep(1)
if __name__ == "__main__":

    p = Process(target=print_numbers)

    p.start()
    p.join()

    #multiprocessing ex2

from multiprocessing import Process
import time


def task(name):

    for i in range(3):
        print(name, "running")
        time.sleep(1)


if __name__ == "__main__":

    p1 = Process(target=task, args=("Process1",))
    p2 = Process(target=task, args=("Process2",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()   


#multithreading
from threading import Thread
import time

def task():
    for i in range(5):
        print("Task running")
        time.sleep(1)

t = Thread(target=task)
t.start()
t.join()

#multithreading ex2
from threading import Thread
import time


def task(name):

    for i in range(3):
        print(name, "running")
        time.sleep(1)


t1 = Thread(target=task, args=("Thread1",))
t2 = Thread(target=task, args=("Thread2",))

t1.start()
t2.start()

t1.join()
t2.join()
