from Utils.input_manager import getInput
from Day5.part1 import define_buttons
f = getInput(__file__, "input")

button_list = define_buttons(f[0].split())
achieved_numbers = set()
queue = ["0"] # list of numbers that can still potentially generate numbers with 4 or fewer digits

while len(queue) > 0:
    value = queue.pop()
    for button in button_list:
        new_value = button(value)
        if len(new_value) <= 4 and new_value not in achieved_numbers:
            queue.append(new_value)
            achieved_numbers.add(new_value)

total = sum(int(num) for num in achieved_numbers)
