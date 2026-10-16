"""Simple BFS path over adjacency."""


from collections import deque


def shortest_path(adj, src, dst):
    if src == dst:
        return [src]
    q = deque([(src, [src])])
    seen = {src}
    while q:
        u, path = q.popleft()
        for v in adj.get(u, ()):
            if v in seen:
                continue
            if v == dst:
                return path + [v]
            seen.add(v)
            q.append((v, path + [v]))
    return []
