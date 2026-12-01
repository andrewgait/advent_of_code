# Advent of code 2025, day 10

# open file
input = open("advent10_input.txt", "r")
# input = open("advent10_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def part1():

    answer = 0

    diagrams = []
    wirings = []
    # joltages = []
    for input_line in input_array:
        splitspace = input_line[:-1].split(" ")
        diagrams.append(splitspace[0][1:-1])
        wiring = []
        for n in range(1, len(splitspace)-1):
            wiring_str = splitspace[n][1:-1].split(",")
            wiring.append([int(ws) for ws in wiring_str])

        wirings.append(wiring)
        # joltages.append(splitspace[-1][1:-1])

    for diagram, wiring in zip(diagrams, wirings):
        print(diagram, wiring)

        test_diagram = [diagram[n] for n in range(len(diagram))]
        n_wires = len(wiring)
        current_diagrams = [["." for n in range(len(diagram))]]
        print(current_diagrams, test_diagram)

        match = False
        press = 0
        while not match:
            press += 1
            new_diagrams = []
            # print(n_wires)
            for n in range(n_wires):
                for current_diagram in current_diagrams:
                    new_diagram = current_diagram.copy()
                    for button in wiring[n]:
                        if current_diagram[button] == ".":
                            new_diagram[button] = "#"
                        else:
                            new_diagram[button] = "."
                    # print(new_diagram)
                    if new_diagram == test_diagram:
                        match = True
                        break
                    else:
                        new_diagrams.append(new_diagram)

                if match:
                    break

            current_diagrams = new_diagrams.copy()

        answer += press
        print("Current answer: ", answer)

    return answer

def part2():

    answer = 0

    # diagrams = []
    wirings = []
    joltages = []
    for input_line in input_array:
        splitspace = input_line[:-1].split(" ")
        # diagrams.append(splitspace[0][1:-1])
        wiring = []
        for n in range(1, len(splitspace)-1):
            wiring_str = splitspace[n][1:-1].split(",")
            wiring.append([int(ws) for ws in wiring_str])

        wirings.append(wiring)
        joltages.append([int(js) for js in splitspace[-1][1:-1].split(",")])

    for wiring, joltage in zip(wirings, joltages):
        print(wiring, joltage)

        n_wires = len(wiring)

        joltage_counts = [[0 for n in range(len(joltage))]]

        match = False
        press = 0
        while not match:
            press += 1
            new_joltage_counts = []
            # print(press, len(joltage_counts), joltage_counts)
            # print(n_wires)
            for joltage_count in joltage_counts:
                for n in range(n_wires):
                    new_joltage_count = joltage_count.copy()
                    for button in wiring[n]:
                        new_joltage_count[button] += 1
                    # print(new_diagram)
                    if new_joltage_count == joltage:
                        match = True
                        break
                    else:
                        # if any count is bigger than the test value then don't copy this set of counts on
                        count_bigger = False
                        for n in range(len(joltage)):
                            if new_joltage_count[n] > joltage[n]:
                                count_bigger = True
                                # print(new_joltage_count, joltage)
                                break
                        if not count_bigger:
                            new_joltage_counts.append(new_joltage_count)

                if match:
                    break

            joltage_counts = new_joltage_counts.copy()
            print(press)
            # if press > 20:
            #     match= True

        answer += press
        print("Current answer: ", answer)

    return answer

# print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
