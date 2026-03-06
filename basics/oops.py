#class and object
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car: {self.year} {self.make} {self.model}")

car1 = Car("Toyota", "Camry", 2022)
car1.display_info() 

#object-oriented programming concepts
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        pass

class Dog(Animal):
    def speak(self):
        return "Woof!"

class Cat(Animal):
    def speak(self):
        return "Meow!"

dog = Dog("Buddy")
cat = Cat("Whiskers")

print(dog.name, dog.speak())
print(cat.name, cat.speak())
####


class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def show_balance(self):
        print(self.owner, "balance:", self.balance)

account = BankAccount("Nandini", 1000)
account.deposit(500)
account.withdraw(200)
account.show_balance()

#inheritance 
class Employee:       #parent class


    def __init__(self, name, salary):    #attribute of the parent class

        self.name = name
        self.salary = salary

    def display_info(self):

        print("Employee Name:", self.name)
        print("Salary:", self.salary)


class Developer(Employee):      #child class of Employee

    def __init__(self, name, salary, programming_language):

        super().__init__(name, salary)       #calling the parent class constructor

        self.programming_language = programming_language


    def show_skill(self):

        print(self.name, "codes in", self.programming_language)


class Manager(Employee):     #child class of Employee

    def __init__(self, name, salary, team_size):

        super().__init__(name, salary)

        self.team_size = team_size


    def show_team(self):

        print(self.name, "manages a team of", self.team_size)



dev = Developer("Nandini", 70000, "Python")     
mgr = Manager("Rahul", 90000, 5)

dev.display_info()
dev.show_skill()

print()

mgr.display_info()
mgr.show_team()



#polymorphism
class Payment:       #base class        

    def pay(self, amount):     #method to be overridden by subclasses
        print("Processing payment")

class CreditCardPayment(Payment):       #derived class

    def pay(self, amount):         #overriding the pay method
        print("Paid", amount, "using Credit Card")

class PayPalPayment(Payment):           #derived class

    def pay(self, amount):             #overriding the pay method
        print("Paid", amount, "using PayPal")

class UPIPayment(Payment):          #derived class

    def pay(self, amount):            #overriding the pay method
        print("Paid", amount, "using UPI")         

payments = [
    CreditCardPayment(),
    PayPalPayment(),
    UPIPayment()
]
for payment in payments:
    payment.pay(500)


#encapsulation
class Student:

    def __init__(self, name):
        self.name = name        #public attribute
        self._grade = None      #protected attribute
        self.__id = 12345       #private attribute

s = Student("Nandini")
print(s.name)
print(s._grade)
print(s._Student__id) 

#to access private attribute, we use getter method
class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

account = BankAccount(5000)
print(account.get_balance())

#Modifying Private Variables (Setter Method)
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def get_balance(self):
        return self.__balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
account = BankAccount(1000)
account.deposit(500)
print(account.get_balance())

#abstraction
from abc import ABC, abstractmethod      #abstract base class

class Payment(ABC):                     #abstract class
    @abstractmethod
    def pay(self, amount):
        pass

class CreditCard(Payment):             #derived class implementing the abstract method
    def pay(self, amount):
        print("Paid", amount, "using Credit Card")

class PayPal(Payment):            #derived class implementing the abstract method
    def pay(self, amount):
        print("Paid", amount, "using PayPal")

class UPI(Payment):               #derived class implementing the abstract method
    def pay(self, amount):
        print("Paid", amount, "using UPI")

payments = [
    CreditCard(),
    PayPal(),
    UPI()
]
for p in payments:
    p.pay(1000)


