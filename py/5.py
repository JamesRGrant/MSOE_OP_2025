# Requirements:
# - Count the number of repeated letters that are 3 or more in the input
# - Hellooo  theeeeeeere
# - That was 2
count = 0
while True:
    try:
        line = input().lower()
    except EOFError:
        break

    
    i = 0
    while i < len(line):
        run_length = 1
        while i + 1 < len(line) and line[i] == line[i + 1] and (line[i] >= 'a' and line[i] <= 'z'):
            run_length += 1
            i += 1
        if run_length >= 3:
            # print('  ', line[i], 'run of', run_length)
            count += 1
        i += 1

print(count)