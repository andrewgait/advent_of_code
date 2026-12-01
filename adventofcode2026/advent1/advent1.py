# Advent of code 2025, day 1

# open file
input = open("advent1_input.txt", "r")
# input = open("advent1_test_input.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 1

    val_dict = {}

    for n in range(len(input_array)):
        val = int(input_array[n])
        if val in val_dict.keys():
            val_dict[val] += 1
        else:
            val_dict[val] = 1

    print(val_dict)
    sorted_dict = dict(sorted(val_dict.items(), key = lambda item: item[1], reverse=True))

    count = 0
    for key in sorted_dict.keys():
        answer *= key
        count += 1
        if count == 3:
            break

    return answer

def part2():

    answer = 1

    val_dict = {}

    for n in range(len(input_array)):
        val = int(input_array[n])
        if val in val_dict.keys():
            val_dict[val] += 1
        else:
            val_dict[val] = 1

    print(val_dict)
    sorted_dict = dict(sorted(val_dict.items(), key = lambda item: item[1]))

    count = 0
    for key in sorted_dict.keys():
        answer *= key
        count += 1
        if count == 3:
            break

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
