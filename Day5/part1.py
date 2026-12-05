from Utils.input_manager import getInput
import math
f = getInput(__file__, "input")

def create_button(btn_type, value, value2): # returns a function representing the given button.
    # type is the identifier of the button
    # value and value2 are the numbers in the button
    def button1(num_string): # represents the append button
        if num_string == "0":
            num_string = str(value)
        else:
            num_string = num_string + str(value)
        return num_string

    def button2(num_string): # represents the multiplication button
        num_string = str(int(num_string)*value)
        return num_string

    def button3(num_string): # represents the floor division button
        num_string = str(math.floor(int(num_string)/value))
        return num_string

    def button4(num_string): # represents the replace button
        return num_string.replace(str(value), str(value2))

    def button5(num_string): # reperesents the octal button
        return str(oct(int(num_string)))[2:]

    def button6(num_string): # represents the remove last character button
        if len(num_string) == 1:
            num_string = "0"
        else:
            num_string = num_string[:-1]
        return num_string

    button_dictionary = {None: button1, "*": button2, "/": button3, "->": button4, "oct": button5, "bksp": button6}
    return button_dictionary[btn_type]

def identify_number_string(text): # extracts all numbers from the given input, and returns them in a list
    cleaned_text = "".join(char if char.isdigit() else " " for char in text)
    numbers = [int(num) for num in cleaned_text.split()]
    numbers += [None] * (2 - len(numbers))
    return tuple(numbers)

def define_buttons(input_list): # returns a list containing a function for each button
    button_list = []
    identifier_list = ["*", "/", "->", "oct", "bksp"]
    for button in input_list:
        type = None
        value, value2 = identify_number_string(button)
        for identifier in identifier_list:
            if identifier in button:
                type = identifier
                break
        button_list.append(create_button(type, value, value2))
        continue
    return button_list

def solve_part_one():
    button_list = define_buttons(f[0].split())
    possible_orders = []
    achieved_numbers = set()

    for button1 in button_list: # finds all combinations of 1, 2 or 3 buttons
        possible_orders.append([button1])
        for button2 in button_list:
            possible_orders.append([button1, button2])
            for button3 in button_list:
                possible_orders.append([button1, button2, button3])

    for sequence in possible_orders: # performs every possible sequence of button inputs, and collects their results
        num = "0"
        for button in sequence:
            num = button(num)
        achieved_numbers.add(num)

    total = 0
    for num in achieved_numbers: # sum the results to get final answer
        total += int(num)
    print(f"total is: {total}")

if __name__ == "__main__":
    solve_part_one()