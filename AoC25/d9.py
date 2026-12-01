from itertools import permutations
with open('d9_input.txt', 'r') as f:
    x = f.read().split()
test = [
    "7,1"
    ,"11,1"
    ,"11,7"
    ,"9,7"
    ,"9,5"
    ,"2,5"
    ,"2,3"
    ,"7,3"
 ]

def calc_area(pos1, pos2):
    x1, y1 = [int(n) for n in pos1.split(',')]
    x2, y2 = [int(n) for n in pos2.split(',')]
    a = (abs(x1-x2)+1) * (abs(y1-y2)+1)
    return a#print(a)

def check_areas(input_list):
    p = permutations(input_list, r=2)
    p = list(set(p))
    areas = []
    for x in p:
    
        areas.append(calc_area(*x))
    return areas
part_1 = max(check_areas(x))
print(f"Part 1: {part_1}")
test_set = max(check_areas(test))
print(f"Test Set: {test_set}. Matches expected: {test_set == 50}")

#Part 1 - 4776487744 Correct
