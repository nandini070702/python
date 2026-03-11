#simple async
import asyncio

async def task():

    print("Task started")
    await asyncio.sleep(2)
    print("Task finished")

asyncio.run(task())

#multiple async tasks
import asyncio

async def task1():
    print("Task 1 started")
    await asyncio.sleep(2)    
    print("Task 1 finished")
async def task2():
    print("Task 2 started")
    await asyncio.sleep(1)    #shorter sleep to show concurrency
    print("Task 2 finished")
async def main():
    await asyncio.gather(task1(), task2())
asyncio.run(main())

#Async API Request
import aiohttp
import asyncio
async def fetch_data(url):
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            data = await response.text()
            print("Received data from", url)

async def main():

    urls = [
        "https://api.github.com",
        "https://httpbin.org/get"
    ]
    tasks = []
    for url in urls:
        tasks.append(fetch_data(url))
    await asyncio.gather(*tasks)

asyncio.run(main())


#async timeout
import asyncio
async def slow_task():
    await asyncio.sleep(5)
    print("Finished")

async def main():
    try:
        await asyncio.wait_for(slow_task(), timeout=2)
    except asyncio.TimeoutError:
        print("Task took too long")

asyncio.run(main())


#singleton pattern 
class Singleton:     #defineclass Singleton
    _instance = None

    def __new__(cls):     
        if cls._instance is None:           #check if an instance already exists
            cls._instance = super().__new__(cls)        #create a new instance if it doesn't exist
        return cls._instance

s1 = Singleton()
s2 = Singleton()
print(s1 is s2)  # Output: True


#factory pattern
class Dog:
    def speak(self):
        return "Dog barks"


class Cat:
    def speak(self):
        return "Cat meows"

class AnimalFactory:        #factory class to create objects

    def get_animal(self, animal_type):
        if animal_type == "dog":
            return Dog()
        
        elif animal_type == "cat":
            return Cat()

factory = AnimalFactory()
animal = factory.get_animal("dog")
print(animal.speak())



#strategy pattern
class CreditCard:
    def pay(self, amount):
        print("Paid", amount, "using Credit Card")


class UPI:
    def pay(self, amount):
        print("Paid", amount, "using UPI")

class PaymentContext:
    def __init__(self, strategy):
        self.strategy = strategy

    def make_payment(self, amount):
        self.strategy.pay(amount)

payment = PaymentContext(UPI())

payment.make_payment(1000)

#decorators pattern
def logger(func):    #decorator function that takes a function as an argument

    def wrapper():
        print("Function started")
        func()
        print("Function finished")
    return wrapper


@logger
def process_data():

    print("Processing data")

process_data()