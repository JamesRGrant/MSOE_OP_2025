# Requirements:
# - Count 'o' in the intpu file

# Read stdin until #####
sum = 0
while True:
    line = input()
    if line[0] == '#':
        break
    sum += line.count('o')

print(sum)