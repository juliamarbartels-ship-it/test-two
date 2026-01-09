
# getting back used to python

# importing modules
import math
import random

# convert time
total_seconds = 40271
print(f"That is {total_seconds//3600} hours,  {(total_seconds % 3600)//60} minutes, {(total_seconds % 360) % 60} seconds.")

# calculate hypotenuse
a = 3
b = 4
hypotenuse = math.sqrt(a**2 + b**2)
print(f"Given sides a= {a} and b= {b}, the hypotenuse is {hypotenuse}")

# check if number even, positive
number = 3
if number // 2 == 0:
    print(f"{number} is even")
else:
    print(f"{number} is odd")

if number > 0:
    print(f"{number} is positive")
else:
    print(f"{number} is negative")

# cat classifier
cat_type = "Persian"

if cat_type == "Persian":
    print("This cat is very fluffy!")
elif cat_type == "Siamese":
    print("This cat is very vocal!")
else: 
    print("I don't know this cat breed!")

# # practice while loop
# x = 1
# while x < 1000:
#     print(x)
#     x = 2 * x
# print(x)

# # talk to user
# name = input("Hello, what is your name?")
# print(f"Hi, {name}")
# age = input("How old are you?")
# age_int = int(age)
# print(f"In 5 years, you will be {age_int + 5}")

# dice roll
die_number = random.randint(1, 6)
print(die_number)
other_die_number = random.randint(1,6)
print(other_die_number)
print(f" The sum is {die_number + other_die_number}")


