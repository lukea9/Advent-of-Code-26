# Advent of Code 2026 Solutions
My solutions for 2026 Advent of Code, using a mix of Lua and Python. This year I've decided to keep external libraries (aside from `math`) to a minimum and code everything from scratch.

## Project Structure

```text
Advent of code 26/
├── Day1/ ... Day24/
│   ├── part1.py          # part 1 solution
│   ├── part2.py          # part 2 solution (generally reuses functions from part1)
│   └── test.txt          # file to test the example inputs given with my approach
├── Utils/
│   └── input_manager.py  # contains helper function to load and clean the puzzle input 
└── README.md
```

| Day | Language | Links |
| :--- | :--- | :--- |
| Day 1 | Python | [Code](./Day1) · [Notes](#day-1-python) |
| Day 2 | Python | [Code](./Day2) · [Notes](#day-2-python) |


## Progress and Notes

### Day 1 (Python)
For this day, I had to find the 3 most common and then the 3 least common values from a list. To do this, I mapped the frequencies of each item into a dictionary, sorted the items into a list by count, and sliced the ends.

### Day 2 (Python)

#### Part 1
For Part 1, I had to calculate the sum of forward distances between characters in a repeating string (`roygbv`). For example, `ro` returns `6 + 1` (`r` to `r` is 6, `r` to `o` is 1). To do this, I found the index of the current character and the index of the next character. If the next index is less than or equal to the current one, the distance is `6 - current_index + next_index`; otherwise, the distance is simply `next_index - current_index`.

#### Part 2
For Part 2, I had to rearrange the input string to maximize distance covered. To do this, I created a dictionary containing the amount of each character, checked downwards from a distance of 6 until I found an available character, decremented its count by 1, and appended it to the new sequence.
