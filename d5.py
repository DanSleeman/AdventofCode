with open('d5_input.txt', 'r') as f:
    x = f.read().split('\n\n')
fresh = x[0].split()
ingredients = x[1].split()

test = """3-5
10-14
16-20
12-18

1
5
8
11
17
32"""
test = test.split('\n\n')
test_fresh = test[0].split()
test_ingredients = test[1].split()

def check_fresh(i,fresh):
    for f in fresh:
        s, e = f.split('-')
        if int(s) <= int(i) <= int(e):
            return 1
    return 0

fresh_ingredients = 0
for i in ingredients:
    fresh_ingredients += check_fresh(i, fresh)
print(f"Part 1: {fresh_ingredients}")

fresh_ingredients = 0
for i in test_ingredients:
    fresh_ingredients += check_fresh(i, test_fresh)
print(f"Test 1: {fresh_ingredients}")
print(f"Test 1 pass: {fresh_ingredients == 3}")
# Part 1 - 690 - Correct

def count_fresh(fresh):
    new_fresh = []
    for f in fresh:
        s, e = f.split('-')
        