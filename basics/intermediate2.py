#multithreading
import threading
import time

def task(name):
    for i in range(3):
        print(f"{name} is running")
        time.sleep(1)

t1 = threading.Thread(target=task, args=("Thread-1",))
t2 = threading.Thread(target=task, args=("Thread-2",))

t1.start()
t2.start()

t1.join()
t2.join()

print("Program finished")

#multiprocessing
from multiprocessing import Process
import time

def task(name):
    for i in range(3):
        print(f"{name} is running")
        time.sleep(1)

if __name__ == "__main__":       #important for multiprocessing to avoid recursive process creation on Windows

    p1 = Process(target=task, args=("Process-1",))
    p2 = Process(target=task, args=("Process-2",))

    p1.start()
    p2.start()

    p1.join()
    p2.join()
    print("Program finished")


#iterators
class Counter:

    def __init__(self, max_value):
        self.max = max_value
        self.current = 1

    def __iter__(self):
        return self

    def __next__(self):

        if self.current <= self.max:
            value = self.current
            self.current += 1
            return value
        else:
            raise StopIteration
counter = Counter(5)

for num in counter:
    print(num)


#exception handling
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2

    print("Result:", result)

except ZeroDivisionError:
    print("Error: Cannot divide by zero")

except ValueError:
    print("Error: Please enter valid numbers")
 
except Exception as e:            #general exception handling to catch any other exceptions that may occur
    print("An error occurred:", e)

finally:                                        #finally block
    print("Program finished") 


#exceptions with else block
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2    
except ZeroDivisionError:
    print("Error: Cannot divide by zero")
except ValueError:
    print("Error: Please enter valid numbers")
except Exception as e:
    print("An error occurred:", e)
else:
    print("Result:", result)
    