# Requirements
# - 4 letter squares (2 lines)
# - Find words
# - Cross diagonal once
# - Match to dictionary
# Design
# - Read dictionary, reduce to 4 letter words
# - in uper left, only:
#   - clockwise
#   - counterclockwise
#   - Z
#   - N
# - Repeat for each starting letter 

# Load dictionary from 'dictionary.txt'
dictionary = set()
with open('dictionary.txt', 'r') as f:
    for line in f:
        word = line.strip().lower()
        if len(word) == 4:
            dictionary.add(word)    

# Read input, first line is number of squares
num_squares = int(input())

for i in range(num_squares):
    line1 = input().lower().split()
    line2 = input().lower().split()

    found_words = set()

    # What a mess...

    # Clockwise
    word1 = line1[0] + line1[1] + line2[1] + line2[0]
    if word1 in dictionary:
        found_words.add(word1)

    # Counterclockwise
    word2 = line1[0] + line2[0] + line2[1] + line1[1]
    if word2 in dictionary:
        found_words.add(word2)

    # Z pattern
    word3 = line1[0] + line1[1] + line2[0] + line2[1]
    if word3 in dictionary:
        found_words.add(word3)

    # N pattern
    word4 = line2[0] + line2[1] + line1[0] + line1[1]
    if word4 in dictionary:
        found_words.add(word4)

    # Start in upper right
    # Clockwise
    word5 = line1[1] + line2[1] + line2[0] + line1[0]
    if word5 in dictionary:         
        found_words.add(word5)  
    # Counterclockwise                  
    word6 = line1[1] + line1[0] + line2[0] + line2[1]
    if word6 in dictionary:         
        found_words.add(word6)  
    # Z pattern         
    word7 = line1[1] + line1[0] + line2[1] + line2[0]
    if word7 in dictionary:         
        found_words.add(word7)  
    # N pattern
    word8 = line2[1] + line2[0] + line1[1] + line1[0]
    if word8 in dictionary:         
        found_words.add(word8)      

    # Start in lower left
    # Clockwise
    word9 = line2[0] + line1[0] + line1[1] + line2[1]
    if word9 in dictionary:         
        found_words.add(word9)  
    # Counterclockwise      
    word10 = line2[0] + line2[1] + line1[1] + line1[0]
    if word10 in dictionary:         
        found_words.add(word10)  
    # Z pattern
    word11 = line2[0] + line1[0] + line1[1] + line2[1]
    if word11 in dictionary:         
        found_words.add(word11)     

    # N pattern
    word12 = line1[0] + line1[1] + line2[0] + line2[1]
    if word12 in dictionary:
        found_words.add(word12)

    # start in lower right
    # Clockwise
    word13 = line2[1] + line2[0] + line1[0] + line1[1]
    if word13 in dictionary:         
        found_words.add(word13) 
    # Counterclockwise
    word14 = line2[1] + line1[1] + line1[0] + line2[0]
    if word14 in dictionary:         
        found_words.add(word14) 
    # Z pattern
    word15 = line2[1] + line1[1] + line2[0] + line1[0]
    if word15 in dictionary:         
        found_words.add(word15)
    # N pattern
    word16 = line1[0] + line1[1] + line2[0] + line2[1]
    if word16 in dictionary:         
        found_words.add(word16)

    # Print results
    print(i, ': ', end="")
    if found_words:
        for word in sorted(found_words):
            print(word, ' ', end="")
        print()
    else:
        print("no matches")
