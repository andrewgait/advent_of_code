# Advent of code 2025, day 2

# open file
input = open("advent2_input.txt", "r")
# input = open("advent2_test_input.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    rep_str = "roygbv"

    input_str = input_array[0][:-1]
    print(input_str)

    current_pos = "r"

    for char in input_str:
        # print(char)
        if char == current_pos:
            answer += 6
        elif rep_str.index(char) > rep_str.index(current_pos):
            answer += (rep_str.index(char) - rep_str.index(current_pos))
            current_pos = char
        else:
            # the index of the input char is less than the index of the current pos
            # so the steps needed to get from one to the next in the repeating string
            # is 6 - (pos - char)
            answer += 6 - (rep_str.index(current_pos)-rep_str.index(char))
            current_pos = char

    return answer

def part2():

    answer = 0
    rep_str = "roygbv"

    input_str = input_array[0][:-1]
    # input_str = "groovyyoyo"
    print(input_str)

    # Rearrange the string to "rvbgyo" order since this gives the highest possible "distance travelled"
    order_str = "rvbgyo"
    arranged_str = ""
    for or_char in order_str:
        # Find the number of times this character appears in the input
        n_char = input_str.count(or_char)
        for _ in range(n_char):
            arranged_str += or_char

    print(arranged_str)

    current_pos = "r"

    for char in arranged_str:
        # print(char)
        if char == current_pos:
            answer += 6
        elif rep_str.index(char) > rep_str.index(current_pos):
            answer += (rep_str.index(char) - rep_str.index(current_pos))
            current_pos = char
        else:
            # the index of the input char is less than the index of the current pos
            # so the steps needed to get from one to the next in the repeating string
            # is 6 - (pos - char)
            answer += 6 - (rep_str.index(current_pos)-rep_str.index(char))
            current_pos = char

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
