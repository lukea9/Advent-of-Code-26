from Utils.input_manager import getInput
f = getInput(__file__, "test")
y = 0
x = 0
total_squares = 0
for row in f:
    for char in row:
        if char == "#":
            shift = 1
            distance = (next_index - x) if ((next_index := row.find("#", x + shift)) != -1) else None
            while distance is not None:
                if y+distance < len(f) and f[y+distance][x] == "#" and f[y+distance][x+distance] == "#":
                    total_squares += 1
                shift = distance + 1
                distance = (next_index - x) if ((next_index := row.find("#", x + shift)) != -1) else None
        x += 1
    y += 1
    x = 0
print(total_squares)