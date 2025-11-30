# Requirements:
#  Telephone game.
#  Input is number of WORDS and TRANSMISSION rate.
#  How many people at at least 25%
# Design:
#  3 words at 80% = .8 * .8 * .8 = VAL
#  2nd person = .8 * .8 * .8 * .8 * .8 * .8 
#   or VAL * VAL

# Read 2 lines of input
# Count the number of words in the first line
# Second line is a float
words = len(input().split())
transmission_rate = float(input())/100.0

val = transmission_rate ** words
walker = val
person = 1

while walker >= 0.25:
    person += 1
    print('  Person', person, 'hears at', walker)
    walker = walker * val

print(person)
