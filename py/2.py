# Requirements:
# - Print the animal from problem 1 multiple times horizontally
# - Consistent spacing between, 1 to 4 spaces
# - Times = 1+
# Design:
# - Does not say avoid trailing spaces, so just including 2 spaces in the strings

# array of strings for the dog head, with spacing incor
dog_head = [
    ' ___  _________  ___   ',
    '/   \\/         \\/   \\  ',
    '|   ||  O   O  ||   |  ',
    '|   ||    @    ||   |  ',
    '\\___/\\    |    /\\___/  ',
    '      \\__/_\\__/        ',
    '         \\|/           '
]

# get input for number of times to print
times = int(input("Enter number of times to print the dog head: "))

# print the dog head the specified number of times
for line in dog_head:
    print(line * times)