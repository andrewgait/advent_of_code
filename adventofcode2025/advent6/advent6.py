# Advent of code 2025, day 6

# open file
input = open("advent6_input.txt", "r")
# input = open("advent6_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    math_vals = []
    for input_line in input_array:
        math_val = []
        this_val = ""
        for n in range(len(input_line)):
            if input_line[n] == " ":
                if this_val != "":
                    math_val.append(this_val)
                    this_val = ""
            elif (n == len(input_line)-1):
                math_val.append(this_val)
            else:
                this_val = this_val + input_line[n]

        math_vals.append(math_val)

    print(math_vals)

    for m in range(len(math_vals[0])):
        if math_vals[len(math_vals)-1][m] == "*":
            prod_val = 1
            for n in range(len(math_vals)-1):
                prod_val *= int(math_vals[n][m])
            print("product ", prod_val)
            answer += prod_val
        elif math_vals[len(math_vals)-1][m] == "+":
            sum_val = 0
            for n in range(len(math_vals)-1):
                sum_val += int(math_vals[n][m])
            print("sum ", sum_val)
            answer += sum_val

    return answer

def part2():

    answer = 0

    # The final line will tell us how many spaces i.e. how long each sum is...

    final_line = input_array[-1][:-1]
    final_length = len(final_line)

    operators = []
    lengths = []
    length = 0
    for n in range(len(final_line)):
        if final_line[n] == " ":
            length += 1
        else:
            operators.append(final_line[n])
            if length != 0:
                lengths.append(length)
                length = 0

    max_length = 0
    for input in input_array:
        if len(input[:-1]) > max_length:
            max_length = len(input[:-1])

    lengths.append(max_length-final_length+1)

    print(operators)
    print(lengths)

    # It might be right-to-left but it doesn't actually matter because addition and multiplication are commutative
    n_elements = len(input_array)-1
    current_pos = 0
    for n in range(len(operators)):
        operator = operators[n]
        length = lengths[n]
        if operator == "*":
            prod_val = 1
            for ll in range(length):
                el_s = ""
                for n_e in range(n_elements):
                    el_s += input_array[n_e][ll+current_pos]
                prod_val *= int(el_s)
            answer += prod_val
        elif operator == "+":
            sum_val = 0
            for ll in range(length):
                el_s = ""
                for n_e in range(n_elements):
                    el_s += input_array[n_e][ll+current_pos]
                sum_val += int(el_s)
            answer += sum_val

        current_pos += length + 1

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
