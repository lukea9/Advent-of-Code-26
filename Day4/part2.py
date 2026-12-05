from Utils.input_manager import getInput
from Day4.part1 import find_minimum_string
f = getInput(__file__, "input")

giant_string = "".join(f)
print(giant_string)
minimum_string = find_minimum_string(giant_string)
print(len(minimum_string))