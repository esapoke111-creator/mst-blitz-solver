from glob import glob

path = glob("/input/*")[0]
nums = iter(map(int, open(path, "rb").read().split()))
n = next(nums)
next(nums)  # m, the edge lines themselves say the rest
edges = sorted((w, u, v) for u, v, w in zip(nums, nums, nums))

parent = list(range(n))
size = [1] * n
total = 0
taken = 0
need = n - 1

for w, u, v in edges:
    while parent[u] != u:
        parent[u] = parent[parent[u]]
        u = parent[u]
    while parent[v] != v:
        parent[v] = parent[parent[v]]
        v = parent[v]
    if u != v:
        if size[u] < size[v]:
            u, v = v, u
        parent[v] = u
        size[u] += size[v]
        total += w
        taken += 1
        if taken == need:
            break

answer = total if taken == need else -1
open("/output/" + path.split("/")[-1][:-2] + "out", "w").write(str(answer))
