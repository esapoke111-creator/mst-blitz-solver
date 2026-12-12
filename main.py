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
par = parent
siz = size

for w, u, v in edges:
    while par[u] != u:
        par[u] = par[par[u]]
        u = par[u]
    while par[v] != v:
        par[v] = par[par[v]]
        v = par[v]
    if u != v:
        if siz[u] < siz[v]:
            u, v = v, u
        par[v] = u
        siz[u] += siz[v]
        total += w
        taken += 1
        if taken == need:
            break

answer = total if taken == need else -1
open("/output/" + path.split("/")[-1][:-2] + "out", "w").write(str(answer))
