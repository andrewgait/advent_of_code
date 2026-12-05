# Advent of code 2025, day 5

# open file
input = open("advent5_input.txt", "r")
# input = open("advent5_test_input.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def parse_instruction(current_number_str: str, instruction: str):
    old_number_str = ""
    for char in current_number_str:
        old_number_str += char
    if instruction == "[oct]":
        # octal rep
        # oct() return "0oNNNN"
        current_number_str = oct(int(current_number_str))[2:]
    elif instruction == "[bksp]":
        # delete final character of current number
        if len(current_number_str) == 1:
            current_number_str = "0"
        else:
            current_number_str = current_number_str[:-1]
    elif instruction[1] == "*":
        # convert current number_str to int, multiply by value at instruction[2]
        current_number_str = str(int(current_number_str) * int(instruction[2]))
    elif instruction[0] == '[' and instruction [2] == ']':
        # Should just be [N] where N is a number, append N i.e. instruction[1] to end of string
        current_number_str += instruction[1]
    elif instruction[2:4] == "->":
        # replace all instances in current_number_str of instruction[1] with instruction[4]
        new_current_number_str = ""
        for char in current_number_str:
            if char == instruction[1]:
                new_current_number_str += instruction[4]
            else:
                new_current_number_str += char
        current_number_str = new_current_number_str
    else:
        # convert current_number_str to int, divide by value at instruction[2] =, round down
        current_number_str = str(int(current_number_str) // int(instruction[2]))

    if len(current_number_str) > 4:
        return old_number_str
    else:
        return current_number_str


def part1():

    answer = 0
    print(f"oct(10) is {oct(10)}")

    # Test out the individual instructions
    print(f'123 + [oct] is {parse_instruction("123", "[oct]")}')
    print(f'11 + [bksp] is {parse_instruction("11", "[bksp]")}')
    print(f'11 + [*9] is {parse_instruction("11", "[*9]")}')
    print(f'11 + [/4] is {parse_instruction("11", "[/4]")}')
    print(f'11 + [1->9] is {parse_instruction("11", "[1->9]")}')

    # Get the instructions
    instructions = input_array[0][:-1].split(" ")

    print(instructions)

    # Make a set of possible numbers
    possible_numbers = set()
    current_number_str = "0"

    # There is probably a nicer way of writing this...
    for instruction1 in instructions:
        for instruction2 in instructions:
            for instruction3 in instructions:
                inst_result = parse_instruction(current_number_str, instruction1)
                possible_numbers.add(int(inst_result))
                current_number_str = inst_result
                inst2_result = parse_instruction(current_number_str, instruction2)
                possible_numbers.add(int(inst2_result))
                current_number_str = inst2_result
                inst3_result = parse_instruction(current_number_str, instruction3)
                possible_numbers.add(int(inst3_result))
                current_number_str = inst3_result

                # Reset for next calculation
                current_number_str = "0"


    print(possible_numbers)
    answer = sum(possible_numbers)

    return answer

def part2():

    answer = 0
    print(f'test, 8192 + [*2] is {parse_instruction("8192", "[*2]")}')
    print(f'test, 8192 + [9] is {parse_instruction("8192", "[9]")}')
    print(f'test, 8192 + [oct] is {parse_instruction("8192", "[oct]")}')

    # Get the instructions
    instructions = input_array[0][:-1].split(" ")

    print(instructions)

    # Make a set of possible numbers
    possible_numbers = set()
    possible_numbers.add(0)
    current_number_str = "0"
    growing = True

    # Apply every instruction to every number in the current set
    # Stop when the set doesn't grow
    while growing:

        poss_size = len(possible_numbers)
        print(f"set size {poss_size}")
        new_possible_numbers = possible_numbers.copy()

        for possible_number in possible_numbers:
            for instruction in instructions:
                inst_result = parse_instruction(str(possible_number), instruction)
                new_possible_numbers.add(int(inst_result))

        new_size = len(new_possible_numbers)
        if new_size == poss_size:
            growing = False
        else:
            possible_numbers = new_possible_numbers.copy()

    answer = sum(possible_numbers)

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
