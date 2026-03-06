# programing flow => if; if-else; elif

age = 20
if age >= 18:
    print("You are eligible to vote")


age = 16
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are NOT eligible to vote")


marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")


# if with dictionary
student = {
    "name": "NANDINI",
    "age": 23,
    "is_active": True
}

if student["is_active"]:
    print("Student is active")
else:
    print("Student is inactive")



#LOOPS
courses = ["math", "sst", "biology"]

for subject in courses:   #for loop
    print(subject)

student = {
    "name": "NANDINI",
    "age": 23,
    "email": "shriv2@gmail.com"
}

for key in student:
    print(key, student[key])


# while loop
count = 1

while count <= 5:
    print(count)
    count = count + 1

# break
for i in range(1, 10):
    if i == 5:
        break
    print(i)

# continue
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

#real world example
users = ["admin", "guest", "editor"]

for user in users:
    if user == "admin":
        print("Full access")
    else:
        print("Limited access")



#nested loops
age = 17
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Underage")

#Ex2

user_role = "admin"
is_logged_in = True

if is_logged_in:
    if user_role == "admin":
        print("Full access")
    else:
        print("Limited access")
else:
    print("Please login")

 #nested loops with for

for i in range(3):
        for j in range(2):
            print("i:", i, "j:", j)   

#condition

numbers = [1, 2, 3]
for num in numbers:
    if num % 2 == 0:
        print(num, "is even")  
        
