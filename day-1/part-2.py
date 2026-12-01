
"""
- read txt file
- put each number in a list
- get 3 least common numbers
- multiply 3 least common numbers

"""
from collections import Counter
import math

with open("day-1/input.txt", encoding='utf-8') as file:
    input_list = [int(line.strip()) for line in file]

bottom_three=[num for num, count in Counter(input_list).most_common()[:-4:-1]]
print(bottom_three)
result= math.prod(bottom_three)
print(result)
