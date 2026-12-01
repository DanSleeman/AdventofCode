from itertools import groupby
from math import prod

with open('AoC26/d1_input.txt', 'r') as f:
    x = f.read().split()
# x = """57
# 57
# 55
# 57
# 76
# 78
# 57
# 45
# 43
# 78
# 43
# 76
# 43
# 78
# 57
# 45
# 57
# 76
# 43
# 43
# 76""".split()
x.sort()

groups = [(k,len(list(g))) for k, g in groupby(x)]
groups_1 = sorted(groups, key=lambda x: x[1], reverse=True)
groups_2 = sorted(groups, key=lambda x: x[1], reverse=False)
top_3 = prod([int(i[0]) for i in groups_1[:3]])
bottom_3 = prod([int(i[0]) for i in groups_2[:3]])
print(f'Most common: {top_3}')
print(f'Least common: {bottom_3}')