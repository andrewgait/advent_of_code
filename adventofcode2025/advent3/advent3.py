# Advent of code 2025, day 3

# open file
input = open("advent3_input.txt", "r")
# input = open("advent3_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    for input_line in input_array:
        len_line = len(input_line) - 1 # (return)
        max = 0
        max_loc = 0
        for n in range(len_line-1):
            if int(input_line[n]) > max:
                max = int(input_line[n])
                max_loc = n
            if max == 9:
                break

        second_max = 0
        for m in range(max_loc+1,len_line):
            if int(input_line[m]) > second_max:
                second_max = int(input_line[m])

        # print(max, second_max)
        answer += (max * 10) + second_max

    return answer

def part2():

    answer = 0

    for input_line in input_array:
        len_line = len(input_line) - 1 # (return)

        # Need to select 12 numbers
        select = 12
        loop_start = 0
        selected_number = 0
        for ss in range(select-1,-1,-1):
            max = 0
            for n in range(loop_start, len_line-ss):
                if int(input_line[n]) > max:
                    max = int(input_line[n])
                    loop_start = n + 1
                if max == 9:
                    break

            # print(max, ss)
            selected_number += (max * 10**(ss))

        # print(selected_number)

        answer += selected_number

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
