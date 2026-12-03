# Advent of code 2025, day 3

# open file
input = open("advent3_input.txt", "r")
# input = open("advent3_test_input5.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    nx = len(input_array[0][:-1])
    ny = len(input_array)

    print(nx, ny)

    for y in range(ny-1):
        for x in range(nx-1):
            # print(input_array[y][x])
            if input_array[y][x] == "#":
                # Do a check for squares
                if x < y:
                    for sq in range(1,ny-y):
                        if input_array[y+sq][x+sq] == "#" and input_array[y+sq][x] == "#" and input_array[y][x+sq] == "#":
                            answer += 1
                else:
                    for sq in range(1,nx-x):
                        if input_array[y+sq][x+sq] == "#" and input_array[y+sq][x] == "#" and input_array[y][x+sq] == "#":
                            answer += 1


    return answer

def part2():

    answer = 0

    nx = len(input_array[0][:-1])
    ny = len(input_array)

    print(nx, ny)

    for y in range(ny-1):
        for x in range(nx-1):
            # Do a check for squares
            if x < y:
                for sq in range(1,ny-y):
                    # Second loop from 1 to sq to count rotated squares?
                    for ssq in range(1,sq):
                        if input_array[y][x+ssq] == "#" and input_array[y+sq][x+sq-ssq] == "#" and input_array[y+sq-ssq][x] == "#" and input_array[y+ssq][x+sq] == "#":
                            answer += 1

                    # Square on the outside
                    if input_array[y][x] == "#" and input_array[y+sq][x+sq] == "#" and input_array[y+sq][x] == "#" and input_array[y][x+sq] == "#":
                        answer += 1
            else:
                for sq in range(1,nx-x):
                    # Second loop from 1 to sq to count rotated squares?
                    for ssq in range(1,sq):
                        if input_array[y][x+ssq] == "#" and input_array[y+sq][x+sq-ssq] == "#" and input_array[y+sq-ssq][x] == "#" and input_array[y+ssq][x+sq] == "#":
                            answer += 1

                    # Square on the outside
                    if input_array[y][x] == "#" and input_array[y+sq][x+sq] == "#" and input_array[y+sq][x] == "#" and input_array[y][x+sq] == "#":
                        answer += 1


    return answer


print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
