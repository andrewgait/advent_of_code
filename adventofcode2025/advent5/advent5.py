# Advent of code 2025, day 5

# open file
input = open("advent5_input.txt", "r")
# input = open("advent5_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1(input_array):

    answer = 0

    print(input_array)
    # Split into two sections, first ranges
    range_limits = []
    for n in range(len(input_array)):
        if input_array[n] == '\n':
            break
        split_dash = input_array[n][:-1].split("-")
        range_limits.append([int(split_dash[0]), int(split_dash[1])])

    print(range_limits)

    ingredients = []
    for m in range(n+1, len(input_array)):
        ingredients.append(int(input_array[m][:-1]))

    print(ingredients)

    for ingredient in ingredients:
        for range_limit in range_limits:
            if range_limit[0] <= ingredient <= range_limit[1]:
                answer += 1
                break

    return answer

def part2(input_array):

    answer = 0

    print(input_array)
    # Split into two sections, first ranges
    range_limits = []
    min_limit = 1000000000000000000000000
    max_limit = 0
    for n in range(len(input_array)):
        if input_array[n] == '\n':
            break
        split_dash = input_array[n][:-1].split("-")
        range_limits.append([int(split_dash[0]), int(split_dash[1])])
        if range_limits[-1][0] < min_limit:
            min_limit = range_limits[-1][0]
        if range_limits[-1][1] > max_limit:
            max_limit = range_limits[-1][1]

    print(range_limits)
    print(min_limit, max_limit)

    # I'm sure there's a way of doing this using unions of "lists" but I quite like my way

    current = min_limit
    end = max_limit
    while current < end:
        # Find the range containing current
        print("testing current = ", current)
        found_current = False
        for n in range(len(range_limits)):
            if range_limits[n][0] <= current <= range_limits[n][1]:
                range_limit = range_limits.pop(n)
                # Add range top minus current to answer
                print(current, " between ", range_limit[0], range_limit[1])
                answer += range_limit[1] - current + 1
                print("total found ", answer)
                # Update current to the top range limit plus 1
                current = range_limit[1] + 1
                found_current = True
                break

        # If it wasn't found then what?
        if not found_current:
            # Find the new minimum value and start from there
            min_limit = 1000000000000000000000000
            # Need to deal with the case where there is a range inside another range
            remove_index = -1
            for n in range(len(range_limits)):
                if current > range_limits[n][1]:
                    remove_index = n
                elif range_limits[n][0] < min_limit:
                    min_limit = range_limits[n][0]
            if remove_index != -1:
                range_limits.pop(remove_index)
            if current < min_limit:
                current = min_limit


    return answer

print("Part 1 answer: ", part1(input_array))
print("Part 2 answer: ", part2(input_array))
