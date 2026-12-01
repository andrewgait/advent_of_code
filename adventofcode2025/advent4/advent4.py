# Advent of code 2025, day 4

# open file
input = open("advent4_input.txt", "r")
# input = open("advent4_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1(input_array):

    answer = 0

    width = len(input_array[0]) - 1
    height = len(input_array)

    for h in range(height):
        for w in range(width):
            if input_array[h][w] == '@':
                n_rolls = 0
                # Loop around the point
                for hh in range(h-1,h+2):
                    for ww in range(w-1,w+2):
                        if hh >= 0 and hh < height and ww >=0 and ww < width:
                            if input_array[hh][ww] == '@':
                                n_rolls += 1

                n_rolls -= 1  # The roll we were at

                if n_rolls < 4:
                    answer += 1
                    print(h, w, n_rolls)


    return answer

def part2(input_strings):

    answer = 0

    # convert the strings into arrays
    input_array = []
    for input_string in input_strings:
        input_line = []
        for nn in range(len(input_string)-1):
            input_line.append(input_string[nn])

        input_array.append(input_line)

    width = len(input_array[0])
    height = len(input_array)

    # count_rolls = 0

    while True:
        new_input_array = input_array.copy()
        count_rolls = 0
        for h in range(height):
            for w in range(width):
                if input_array[h][w] == '@':
                    n_rolls = 0
                    # Loop around the point
                    for hh in range(h-1,h+2):
                        for ww in range(w-1,w+2):
                            if hh >= 0 and hh < height and ww >=0 and ww < width:
                                if input_array[hh][ww] == '@':
                                    n_rolls += 1

                    n_rolls -= 1  # The roll we were at

                    if n_rolls < 4:
                        count_rolls += 1
                        print(h, w, n_rolls)
                        new_input_array[h][w] = '.'

        if count_rolls == 0:
            break
        answer += count_rolls
        input_array = new_input_array.copy()

        print(" ")
        for h_p in range(height):
            line = ""
            for w_p in range(width):
                line = line + input_array[h_p][w_p]
            print(line)
        print(" ")

    return answer

print("Part 1 answer: ", part1(input_array))
print("Part 2 answer: ", part2(input_array))
