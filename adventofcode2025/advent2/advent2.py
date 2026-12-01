# Advent of code 2025, day 2
import re

# open file
input = open("advent2_input.txt", "r")
# input = open("advent2_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    pattern = re.compile(r'^(.+?)\1$')

    answer = 0
    str_lists = input_array[0].split(",")
    print(str_lists)
    for str_list in str_lists:
        limits = str_list.split("-")
        start = limits[0]
        end = limits[1]
        print(str_list)

        for num in range(int(start),int(end)+1):
            str_num = str(num)
            # print(str_num)

            matches = re.findall(pattern, str_num)
            # print(matches)
            if len(matches) > 0:
                # print(matches, str_num)
                # if len
                answer += num


    return answer

def part2():

    pattern = re.compile(r'^(.+?)\1+$')

    answer = 0
    str_lists = input_array[0].split(",")
    print(str_lists)
    for str_list in str_lists:
        limits = str_list.split("-")
        start = limits[0]
        end = limits[1]
        print(str_list)

        for num in range(int(start),int(end)+1):
            str_num = str(num)
            # print(str_num)

            matches = re.findall(pattern, str_num)
            # print(matches)
            if len(matches) > 0:
                # print(matches, str_num)
                # if len
                answer += num


    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
