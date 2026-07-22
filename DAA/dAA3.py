import heapq

# ==========================================
# Kruskal's Algorithm
# ==========================================

class Kruskal:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = []

    def add_edge(self, u, v, w):
        self.graph.append((w, u, v))

    def find(self, parent, i):
        if parent[i] != i:
            parent[i] = self.find(parent, parent[i])
        return parent[i]

    def union(self, parent, rank, x, y):
        xroot = self.find(parent, x)
        yroot = self.find(parent, y)

        if rank[xroot] < rank[yroot]:
            parent[xroot] = yroot
        elif rank[xroot] > rank[yroot]:
            parent[yroot] = xroot
        else:
            parent[yroot] = xroot
            rank[xroot] += 1

    def mst(self):
        result = []
        i = 0
        e = 0

        self.graph.sort()

        parent = []
        rank = []

        for node in range(self.V):
            parent.append(node)
            rank.append(0)

        while e < self.V - 1:
            w, u, v = self.graph[i]
            i += 1

            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:
                e += 1
                result.append((u, v, w))
                self.union(parent, rank, x, y)

        print("Kruskal's Minimum Spanning Tree")
        total = 0
        for u, v, w in result:
            print(f"{u} -- {v} == {w}")
            total += w
        print("Total Weight =", total)


# ==========================================
# Prim's Algorithm
# ==========================================

def prim(graph, start):
    visited = set()
    min_heap = [(0, start, -1)]
    mst = []
    total = 0

    while min_heap:
        weight, vertex, parent = heapq.heappop(min_heap)

        if vertex in visited:
            continue

        visited.add(vertex)

        if parent != -1:
            mst.append((parent, vertex, weight))
            total += weight

        for neighbor, w in graph[vertex]:
            if neighbor not in visited:
                heapq.heappush(min_heap, (w, neighbor, vertex))

    print("\nPrim's Minimum Spanning Tree")
    for u, v, w in mst:
        print(f"{u} -- {v} == {w}")
    print("Total Weight =", total)


# ==========================================
# Driver Code
# ==========================================

edges = [
    (0, 1, 2),
    (0, 3, 6),
    (1, 2, 3),
    (1, 3, 8),
    (1, 4, 5),
    (2, 4, 7),
    (3, 4, 9)
]

vertices = 5

# Kruskal
k = Kruskal(vertices)
for u, v, w in edges:
    k.add_edge(u, v, w)

k.mst()

# Prim
graph = {i: [] for i in range(vertices)}

for u, v, w in edges:
    graph[u].append((v, w))
    graph[v].append((u, w))

prim(graph, 0)