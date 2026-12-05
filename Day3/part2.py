from Utils.input_manager import getInput
f = getInput(__file__, "input")

# create a list of coordinates where each one represents a #
# loop through list, taking coordinates of current # to be (x1, y1)
# loop onwards for each character after (x1, y1), taking the second points coordinates to be (x2, y2)
# find vector between them (x2 - x1, y2 - y1) = (x', y')
# find perpendicular vectors (-y', x') (y', -x')
# go to your point (x1, y1), check in coordinate list for (x1-y', y1+x') AND (x2-y', y2+x')
# if its there add a square
# go to your point (x1, y1), check in coordinate list for (x1+y', y1-x') AND (x2+y', y2-x')

# create coordinate list
coordinate_list = []
total_squares = 0

for y, row in enumerate(f):
    for x, char in enumerate(row):
        if char == "#":
            coordinate_list.append((x,y))

coordinate_set = set(coordinate_list)

for index, start_coord in enumerate(coordinate_list):
    x1, y1 = start_coord
    for other_coord in coordinate_list[index +1:]:
        x2, y2 = other_coord
        dx = x2-x1
        dy = y2-y1
        #perpendicular_vector1 = [-dy, dx]
        #perpendicular_vector2 = [dy, -dx]
        if (x1 - dy, y1 + dx) in coordinate_set and (x2 - dy, y2 + dx) in coordinate_set:
            total_squares += 1
        if (x1 + dy, y1 - dx) in coordinate_set and (x2 + dy, y2 - dx) in coordinate_set:
            total_squares += 1

total_squares = total_squares // 4
print(total_squares)