
# # chapter 3: iterables + file i/o

# # for loop
# # for i in range(1, 11):
# #     print(i**2)

# # character counter
# # word = input("Tell me a word!")
# # counter = 0
# # for letter in word:
# #     counter = counter + 1
# # print(counter)

# # sum of a list
# numbers = [4, 8, 15, 16, 23, 42]
# sum = 0
# for i in numbers:
#     sum = sum + i
# print(sum)

# # word counter
# sentence = "There was a house."
# words = sentence.split()
# print(words)
# print(len(words))

# # read a file: line counter
# with open("greeting.txt") as file:
#     lines = file.readlines()
# print(len(lines))

# # read and print the content of the file
# with open("greeting.txt") as file:
#     content = file.read()
#     print(content)

# # write files
# with open('output.txt', 'w') as file:
#     file.write('Hello, file!\n')
#     file.write('This is line 2.')

# # file to store personal info
# name = input("What is your name?")
# color = input("What's your favorite color?")
# with open('personal_info.txt', 'w') as file:
#     file.write(f"{name}\n")
#     file.write(color)


# calculate a sum and average
# numbers = [42, 17, 8, 99, 23]
# sum = 0
# n = 0
# for i in numbers:
#     sum = sum + i
#     n = n + 1
# print(sum)
# mean = sum/n
# print(mean)

# 3.9 put it together
with open("numbers.txt") as file:
    numbers = file.read()         # read file as one string

sum = 0
n = 0
for i in numbers.split(','):     # loop over each number separately
    i = int(i)                   # make it understand that it's numbers
    sum = sum + i
    n = n + 1

print(sum)
mean = sum/n
print(mean)