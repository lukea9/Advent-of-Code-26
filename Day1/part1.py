from Utils.input_manager import getInput
import math

f = getInput(__file__, "input")
def sort_input(input_list): # put all ids into a sorted dictionary, with the id as the key and the ammount of occurunces as the value
    input_count = {}
    for line in input_list: 
        input_count[str(line)] = input_count.get(str(line), 0) + 1
    #print(input_count)
    id_list = sorted(input_count.items(), key = lambda x: x[1])
    return id_list

id_list = sort_input(f)
most_common = [int(x[0]) for x in id_list[-3:]] # creates a list with the 3 most common ids
final_answer = math.prod(most_common)
print(final_answer)
