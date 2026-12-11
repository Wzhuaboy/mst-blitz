import os

def main():
    names = os.listdir('/input')
    name = next((f for f in names if f.endswith('.in')), names[0])
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    os.makedirs('/output', exist_ok=True)
    out = '/output/' + (name[:-3] + '.out' if name.endswith('.in') else name + '.out')
    if n == 1:
        ans = 0
    else:
        end = 2 + 3 * m
        edges = sorted(zip(nums[4:end:3], nums[2:end:3], nums[3:end:3]))
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            if u == v:
                continue
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            rv = v
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open(out, 'w') as f:
        f.write(str(ans) + '\n')

main()
