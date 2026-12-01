# Advent of code 2025, day 1

# open file
# input = open("advent1_input_test1.txt", "r")
input = open("advent1_input.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    start = 50
    test_pos = 0
    current_pos = start

    for input_line in input_array:
        direction = input_line[0]
        distance = int(input_line[1:])
        # print(direction, distance)

        if direction == "R":
            current_pos = (current_pos + distance) % 100
        else:
            current_pos = (current_pos - distance) % 100

        if current_pos == 0:
            answer += 1

    return answer

def part2():

    answer = 0

    start = 50
    test_pos = 0
    current_pos = start

    for input_line in input_array:
        direction = input_line[0]
        distance = int(input_line[1:])
        # print(direction, distance)

        through_zero = 0
        if direction == "R":
            if (current_pos + distance) >= 100:
                through_zero = (current_pos + distance) // 100
            current_pos = (current_pos + distance) % 100
        else:
            # Interesting special cases when going left from zero or to land on zero
            if current_pos == 0:
                if (current_pos - distance < -100):
                    through_zero = abs(current_pos - distance) // 100
            else:
                if (current_pos - distance) <= 0:
                    through_zero = (100 + abs(current_pos - distance)) // 100
            current_pos = (current_pos - distance) % 100

        answer += through_zero

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
