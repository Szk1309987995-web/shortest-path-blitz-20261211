import os
from heapq import heappush, heappop

def main():
    in_dir = '/input'
    out_dir = '/output'
    fname = None
    for n in os.listdir(in_dir):
        if n.endswith('.in'):
            fname = n
            break
    if fname is None:
        fname = os.listdir(in_dir)[0]
    case_id = fname[:-3] if fname.endswith('.in') else fname
    with open(os.path.join(in_dir, fname), 'rb') as f:
        data = f.read()

    # Fast parse: one split, ints consumed lazily in input order.
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    q = next(it)

    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        adj[u].append((v, w))

    # Group queries by source, deduplicate identical (s, t) pairs.
    # srcmap: source -> {target: [query indices]}
    srcmap = {}
    for qi in range(q):
        s = next(it)
        t = next(it)
        tm = srcmap.get(s)
        if tm is None:
            srcmap[s] = {t: [qi]}
        else:
            lst = tm.get(t)
            if lst is None:
                tm[t] = [qi]
            else:
                lst.append(qi)

    ans = [-1] * q
    # dist/stamp use a generation counter so no O(N) reset per source.
    dist = [0] * n
    stamp = [0] * n
    gen = 0
    push = heappush
    pop = heappop

    for s, tmap in srcmap.items():
        gen += 1
        remaining = len(tmap)
        dist[s] = 0
        stamp[s] = gen
        heap = [(0, s)]
        while heap:
            d, u = pop(heap)
            # Heap holds only this source's entries, so d != dist[u]
            # alone marks a stale entry.
            if d != dist[u]:
                continue
            lst = tmap.pop(u, None)
            if lst is not None:
                for qi in lst:
                    ans[qi] = d
                remaining -= 1
                if remaining == 0:
                    break
            for v, w in adj[u]:
                nd = d + w
                if stamp[v] != gen or nd < dist[v]:
                    stamp[v] = gen
                    dist[v] = nd
                    push(heap, (nd, v))

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + '.out'), 'w') as f:
        f.write('\n'.join(map(str, ans)))
        f.write('\n')

if __name__ == '__main__':
    main()
