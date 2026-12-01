# Advent of code 2025, day 9

# open file
input = open("advent9_input.txt", "r")
input = open("advent9_input_test1.txt", "r")

input_array = []
# read string into array
for line in input:
    input_array.append(line)

def rectangle_size(p1,p2):
    return (abs(p1[0]-p2[0])+1) * (abs(p1[1]-p2[1])+1)

def part1():

    answer = 0

    coords = []
    for input_line in input_array:
        splitcomma = input_line[:-1].split(",")
        coords.append([int(splitcomma[0]),int(splitcomma[1])])

    print(coords)
    n_coords = len(coords)
    for n in range(n_coords):
        for m in range(n+1,n_coords):
            r_size = rectangle_size(coords[n],coords[m])
            if r_size > answer:
                answer = r_size

    return answer

def part2():

    answer = 0

    coords = []
    for input_line in input_array:
        splitcomma = input_line[:-1].split(",")
        coords.append([int(splitcomma[0]),int(splitcomma[1])])


    coloured_coords = set()
    for n in range(n_coords):
        for m in range(n+1,n_coords):
            # rectangle is [xlimits, ylimits]
            x_limits = []
            if coords[n][0] < coords[m][0]:
                x_limits.append(coords[n][0])
                x_limits.append(coords[m][0]+1)
            else:
                x_limits.append(coords[m][0])
                x_limits.append(coords[n][0]+1)
            y_limits = []
            if coords[n][1] < coords[m][1]:
                y_limits.append(coords[n][1])
                y_limits.append(coords[m][1]+1)
            else:
                y_limits.append(coords[m][1])
                y_limits.append(coords[n][1]+1)

            for x in range(x_limits[0],x_limits[1]):
                for y in range(y_limits[0],y_limits[1]):
                    break

    print(rectangles)

    for n in range(n_coords):
        for m in range(n+1,n_coords):
            r_size = rectangle_size(coords[n],coords[m])
            print(r_size, coords[n], coords[m])

            # So I think we need to test all the points (and break out at the first one that doesn't work
            loop_x = []
            if coords[n][0] < coords[m][0]:
                loop_x.append(coords[n][0])
                loop_x.append(coords[m][0]+1)
            else:
                loop_x.append(coords[m][0])
                loop_x.append(coords[n][0]+1)
            loop_y = []
            if coords[n][1] < coords[m][1]:
                loop_y.append(coords[n][1])
                loop_y.append(coords[m][1]+1)
            else:
                loop_y.append(coords[m][1])
                loop_y.append(coords[n][1]+1)

            inside = True
            for x in range(loop_x[0],loop_x[1]):
                for y in range(loop_y[0],loop_y[1]):
                    # Is x,y not inside another rectangle
                    xy_inside = True
                    for rectangle in rectangles:
                        if x < rectangle[0][0] or x > rectangle[0][1] or y < rectangle[1][0] or y > rectangle[1][1]:
                            xy_inside = False

                            break
                if not xy_inside:
                    inside = False
                    break

            if inside:
                if r_size > answer:
                    answer = r_size

    return answer

print("Part 1 answer: ", part1())
print("Part 2 answer: ", part2())
