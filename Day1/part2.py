from Utils.input_manager import getInput
from Day1.part1 import sort_input
import math
f = getInput(__file__, "input")

id_list = sort_input(f)
least_common = [int(x[0]) for x in id_list[:3]] # creates a list with the 3 least common ids
final_answer = math.prod(least_common)
print(final_answer)
