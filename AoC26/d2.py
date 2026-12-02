
with open('AoC26/d2_input.txt', 'r') as f:
    x = f.read()

tests = [
    ('roygbv',11),
    ('vbgyor',30),
    ('vvvvvv',35)
]

ref = {
    'r':1,
    'o':2,
    'y':3,
    'g':4,
    'b':5,
    'v':6,
}
ref_2 = {
    'r':6,
    'o':1,
    'y':2,
    'g':3,
    'b':4,
    'v':5,
}
def find_distance(instructions):
    end = 0
    current = 'r'
    for c in instructions:
        c_ref = ref[c]
        cur_ref = ref[current]
        if current == c:
            end += 6
        else:
            if c_ref < cur_ref:
                end += 6
            end += c_ref - cur_ref
        current = c
    return end

print(f'Part 1 tests:')
for (t,r) in tests:
    end = find_distance(t)
    print(f'End distance: {end}, compare with {r}')

part_1 = find_distance(x)
print(f'Part 1 distance: {part_1}') # 3914

p2_tests = [
    ('rybryb', 32),
    ('vrvbvg', 33),
    ('groovyyoyo', 55),
    ('roygbvroygbvroygbv', 103)
]

def find_longest(instructions):
    new_inst = sorted(list(instructions), key=lambda x: ref_2[x],reverse=True)
    end = find_distance(new_inst)
    return end

print(f'Part 2 tests:')
for (t,r) in p2_tests:
    end = find_longest(t)
    print(f'End distance: {end}, compare with {r}')

part_2 = find_longest(x)
print(f'Part 2 distance: {part_2}') # 6451