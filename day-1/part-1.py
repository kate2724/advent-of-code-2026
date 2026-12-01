
"""
- read txt file
- put each number in a list
- get 3 most common numbers
- multiply 3 most common numbers

"""
from collections import Counter
import math

with open("day-1/input.txt", encoding='utf-8') as file:
    input_list = [int(line.strip()) for line in file]

top_three=[num for num, count in Counter(input_list).most_common(3)]
result= math.prod(top_three)
print(result)
