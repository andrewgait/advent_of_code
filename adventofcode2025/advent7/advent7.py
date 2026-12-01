# Advent of code 2025, day 7

# open file
input = open("advent7_input.txt", "r")
# input = open("advent7_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    start_x = 0
    for n in range(len(input_array[0])):
        if input_array[0][n] == "S":
            start_x = n
            break

    height = len(input_array)
    start = (0, start_x)
    beams_on = True
    current_beam_positions = set()
    current_beam_positions.add(start)

    while beams_on:
        print("current ", current_beam_positions)
        update_beam_positions = set()
        for current_beam_pos in current_beam_positions:
            current_y = current_beam_pos[0]
            current_x = current_beam_pos[1]
            if input_array[current_y+1][current_x] == ".":
                update_beam_positions.add((current_y+1, current_x))
            elif input_array[current_y+1][current_x] == "^":
                update_beam_positions.add((current_y+1, current_x-1))
                update_beam_positions.add((current_y+1, current_x+1))
                # A split occurred
                answer += 1

        current_beam_positions = update_beam_positions
        print(current_y, answer)
        if current_y >= height-2:
            beams_on = False


    return answer

def part2():

    answer = 0

    start_x = 0
    for n in range(len(input_array[0])):
        if input_array[0][n] == "S":
            start_x = n
            break

    height = len(input_array)
    start = (0, start_x)
    beams_on = True
    # current_beam_positions = set()
    # current_beam_positions.add(start)

    beam_ends = set()
    beam_ends.add(start)
    current_y = 0

    width = len(input_array[0]) - 1
    sum_ends = []
    for n in range(width):
        sum_ends.append(0)
    sum_ends[start[1]] = 1

    while beams_on:
        # print("current beams ", beams)
        new_beam_ends = set()
        for beam in beam_ends:
            current_x = beam[1]
            if input_array[current_y+1][current_x] == ".":
                new_beam_ends.add((current_y+1, current_x))
            elif input_array[current_y+1][current_x] == "^":
                new_beam_ends.add((current_y+1, current_x-1))
                new_beam_ends.add((current_y+1, current_x+1))
                # A split occurred, update the values at each x position
                sum_ends[current_x-1] += sum_ends[current_x]
                sum_ends[current_x+1] += sum_ends[current_x]
                sum_ends[current_x] = 0
                answer += 1

        beam_ends = new_beam_ends.copy()
        print(current_y, len(beam_ends), answer, sum(sum_ends))
        current_y += 1
        if current_y >= height-2:
            beams_on = False

    # Sum all the end values
    answer = sum(sum_ends)

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
