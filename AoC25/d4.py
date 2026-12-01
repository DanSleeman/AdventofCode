with open('d4_input.txt', 'r') as f:
    x = f.read().split()
test = [
    "..@@.@@@@."
    ,"@@@.@.@.@@"
    ,"@@@@@.@.@@"
    ,"@.@@@@..@."
    ,"@@.@@@@.@@"
    ,".@@@@@@@.@"
    ,".@.@.@.@@@"
    ,"@.@@@.@@@@"
    ,".@@@@@@@@."
    ,"@.@.@@@.@."
 ]



def calc_reachable(input_list, i, j):
    directions = {
    "N": (i-1, j), 
    "NE": (i-1, j+1), 
    "E": (i, j+1), 
    "SE": (i+1, j+1), 
    "S": (i+1, j), 
    "SW": (i+1, j-1), 
    "W": (i, j-1), 
    "NW": (i-1, j-1), 
    }
    rolls = 0
    trolls = 0
    for key, (xpos, ypos) in directions.items():
        # print(key)
        if 0 <= ypos < ylimit and 0 <= xpos < xlimit:
            r = input_list[ypos][xpos]
            if r == '@':
                rolls +=1
    if rolls < 4:
        trolls += 1
        if PART_2:
            input_list[j][i] = '.'
    return trolls


def process(input_list):
    global xlimit, ylimit
    input_list = [list(x) for x in input_list]
    rolls = 0
    ylimit = len(input_list)
    while True:
        r = 0
        for i, y in enumerate(input_list):
            xlimit = len(y)
            for j, x in enumerate(y):
                if x == '@':
                    r += calc_reachable(input_list, j, i)
        rolls += r
        if r == 0 or not PART_2:
            break
    return rolls

PART_2 = False
r = process(x)
print(f"Part 1: {r}")
rtest = process(test)
print(f"Test: {rtest}")
print(f"Test case passes: {rtest == 13}")

PART_2 = True
r = process(x)
print(f"Part 2: {r}")
rtest = process(test)
print(f"Test: {rtest}")
print(f"Test case passes: {rtest == 43}")

#Part 1 - 2024 - Too High; Direction checks were wrong for one direction
#Part 1 - 1372 - Correct
#Part 2 - 7922 - Correct