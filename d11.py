with open('d11_input.txt', 'r') as f:
    x = f.read().split("\n")
test = [
    "aaa: you hhh",
    "you: bbb ccc",
    "bbb: ddd eee",
    "ccc: ddd eee fff",
    "ddd: ggg",
    "eee: out",
    "fff: out",
    "ggg: out",
    "hhh: ccc fff iii",
    "iii: out",
]

dataset = {k:v.split() for l in test for k, v in [l.split(': ')]} # Note to self, need to wrap l.split() in list for some reason when using comprehension.

def dfsRec(adj, visited, s, res, p_list):
    visited[s] = True
    res.append(s)

    for i in adj[s]:
        if i == 'out':
            p_list[0] += 1
            print(p_list)
        elif i not in visited.keys():
            dfsRec(adj, visited, i, res, p_list)


def dfs(adj):
    visited = {}
    res = []
    p_list = [0]
    dfsRec(adj, visited, 'you', res, p_list)
    return res, p_list


if __name__ == "__main__":

    res, p = dfs(dataset)
    print(p)
    for node in res:
        print(node, end=" ")