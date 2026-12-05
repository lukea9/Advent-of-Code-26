from Utils.input_manager import getInput
f = getInput(__file__, "test")

# find amount of unique characters in string, let this = x
# take first x letters from the string
# compare first x letters with next x letters, if they match (don't contradict each other), move on
# if you compared a ? with a non ?, change the ? in your comparison string to the non ? character, otherwise leave it be.
# if you reach a comparison that doens't match, increment x by 1 and repeat until you get through the whole string with no contradictions

def compare_strings(string1, string2): # compare string 1 to string 2, overwriting string 1 if a question mark is compared to a non question mark
    match = True
    for index, char in enumerate(string2):
        if string1[index] == "?":
            string1 = string1[:index] + char + string1[index+1:]
        elif string1[index] != char and char != "?":
            match = False
    return string1, match

def find_minimum_string(row):
    for x in range(1, len(row) + 1):
        success = True
        comparison_string = row[:x]
        for count in range(x, len(row), x):
            next_string = row[count:count+x]
            comparison_string, match = compare_strings(comparison_string, next_string)
            if match == False:
                success = False
                continue
        if success:
            return comparison_string

def solve_part_one():
    total_instructions = 0 
    for row in f:
        minimum_string = find_minimum_string(row)
        print(f"minimum string: {minimum_string}")
        total_instructions += len(minimum_string)
    print(total_instructions)

if __name__ == "__main__":
    solve_part_one()
   

