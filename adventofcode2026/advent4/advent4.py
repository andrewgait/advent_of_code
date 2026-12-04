# Advent of code 2025, day 4

# open file
input = open("advent4_input.txt", "r")
# input = open("advent4_test_input2.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)


def get_instructions_required(barcode: str) -> int:
    bar_len = len(barcode)
    for n in range(bar_len):
         repeat_test_str = barcode[:n+1] * bar_len
         if repeat_test_str[:bar_len] == barcode:
             # print(f"{barcode} can be done with {n+1} instructions")
             return n+1


def part1():

    answer = 0
    maxlen = 0

    for input_line in input_array:
        input_line = input_line[:-1]
        bar_len = len(input_line)
        if bar_len > maxlen:
            maxlen = bar_len
        # If a line has either completely ? or all except one then deal with that first
        if input_line.count("?") >= bar_len - 1:
            answer += 1
            print(f"{input_line} has 1 instruction")
        # If a line has no ? then work out the repeating pattern (it must have one...?)
        elif input_line.count("?") == 0:
            print(f"{input_line} has no ?")
            answer += get_instructions_required(input_line)
        # otherwise
        else:
            # the "simplest" thing to do here I guess is to replace the ?s with something already
            # in the string and then retry, and find the smallest length
            min_instr = 10
            print(input_line)
            # create an array of all possible barcodes? then test it?
            possible_barcodes = [""]
            # Find all non ? characters in the string
            known_chars = set()
            for char in input_line:
                if char != "?":
                    known_chars.add(char)
            new_possible_barcodes = []
            for char in input_line:
                if char != "?":
                    for n in range(len(possible_barcodes)):
                        possible_barcodes[n] += char
                else:  # char is a ?
                    for known_char in known_chars:
                        for n in range(len(possible_barcodes)):
                            new_barcode = possible_barcodes[n] + known_char
                            new_possible_barcodes.append(new_barcode)

                    possible_barcodes = new_possible_barcodes.copy()

            barcodes_to_test = []
            for p_barcode in possible_barcodes:
                if len(p_barcode) == len(input_line):
                    barcodes_to_test.append(p_barcode)

            print(len(barcodes_to_test), barcodes_to_test)

            for test_bar in barcodes_to_test:
                n_instr = get_instructions_required(test_bar)
                if n_instr < min_instr:
                    min_instr = n_instr
                    print(f"{test_bar} required {n_instr} instructions")

            answer += min_instr



    print(f"max length of barcode is {maxlen}")

    return answer


# Part 2 required a rethink as there are too many possible barcodes to test; this is inspired by a different solution
# Here we are looking for whether a set of instructions match by creating a table based
# on an increased size and then checking down the columns as to whether the rows are consistent
def min_num_instructions(barcode: str) -> int:
    # NOTE For n instructions to work, every n colours in the barcode
    # should give up to one unique colour (not counting "?"). Thus, we
    # can return the first size for which this is true at all offsets.
    for size in range(1, len(barcode) + 1):
        if all(
            len(set(barcode[offset::size]) - {"?"}) <= 1
            for offset in range(size)
        ):
            return size
    assert False  # The length of the barcode itself will always work


def part2():

    answer = 0

    long_barcode = ""

    for input_line in input_array:
        long_barcode += input_line[:-1]

    print(len(long_barcode), long_barcode)
    print(f"there are {long_barcode.count('?')} question marks")

    # See notes above
    answer = min_num_instructions(long_barcode)

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
