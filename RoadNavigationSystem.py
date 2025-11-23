import heapq
from collections import defaultdict, deque


class Graph:
    def __init__(self, nodes):
        self.nodes = nodes
        self.adj_list = defaultdict(list)
        self.adj_matrix = [[0]*nodes for _ in range(nodes)]

    def add_edge(self, u, v, w):
        
        self.adj_list[u].append((v, w))
        self.adj_list[v].append((u, w))  # undirected


        self.adj_matrix[u][v] = w
        self.adj_matrix[v][u] = w

    def dijkstra(self, source):
        dist = [float("inf")] * self.nodes
        dist[source] = 0
        pq = [(0, source)]

        while pq:
            distance, node = heapq.heappop(pq)

            for neigh, weight in self.adj_list[node]:
                newDist = distance + weight
                if newDist < dist[neigh]:
                    dist[neigh] = newDist
                    heapq.heappush(pq, (newDist, neigh))

        return dist

    def floyd_warshall(self):
        dist = [[float("inf")] * self.nodes for _ in range(self.nodes)]
        for i in range(self.nodes):
            dist[i][i] = 0

        for u in range(self.nodes):
            for v, w in self.adj_list[u]:
                dist[u][v] = w

        for k in range(self.nodes):
            for i in range(self.nodes):
                for j in range(self.nodes):
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        return dist


class ZoneNode:
    def __init__(self, zoneID, name):
        self.zoneID = zoneID
        self.name = name
        self.left = None
        self.right = None
        self.height = 1  # For AVL


class AVLTree:
    
    def getHeight(self, root):
        if not root:
            return 0
        return root.height

    
    def getBalance(self, root):
        if not root:
            return 0
        return self.getHeight(root.left) - self.getHeight(root.right)

    def rightRotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.getHeight(y.left), self.getHeight(y.right))
        x.height = 1 + max(self.getHeight(x.left), self.getHeight(x.right))

        return x

    
    def leftRotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.getHeight(x.left), self.getHeight(x.right))
        y.height = 1 + max(self.getHeight(y.left), self.getHeight(y.right))

        return y

    
    def insert(self, root, zoneID, name):
        if not root:
            return ZoneNode(zoneID, name)

        if zoneID < root.zoneID:
            root.left = self.insert(root.left, zoneID, name)
        else:
            root.right = self.insert(root.right, zoneID, name)

        root.height = 1 + max(self.getHeight(root.left), self.getHeight(root.right))
        balance = self.getBalance(root)

        # Rotations
        if balance > 1 and zoneID < root.left.zoneID:
            return self.rightRotate(root)
        if balance < -1 and zoneID > root.right.zoneID:
            return self.leftRotate(root)
        if balance > 1 and zoneID > root.left.zoneID:
            root.left = self.leftRotate(root.left)
            return self.rightRotate(root)
        if balance < -1 and zoneID < root.right.zoneID:
            root.right = self.rightRotate(root.right)
            return self.leftRotate(root)

        return root



def topological_sort(V, adj):
    indegree = [0] * V
    for u in range(V):
        for v in adj[u]:
            indegree[v] += 1

    q = deque()
    for i in range(V):
        if indegree[i] == 0:
            q.append(i)

    topo = []
    while q:
        node = q.popleft()
        topo.append(node)
        for neigh in adj[node]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                q.append(neigh)

    return topo


def prims(graph):
    visited = [False] * graph.nodes
    pq = [(0, 0)]  # (weight, node)
    mst_cost = 0

    while pq:
        weight, node = heapq.heappop(pq)
        if visited[node]:
            continue
        mst_cost += weight
        visited[node] = True

        for neigh, w in graph.adj_list[node]:
            if not visited[neigh]:
                heapq.heappush(pq, (w, neigh))

    return mst_cost

def kruskal(nodes, edges):
    parent = list(range(nodes))

    def find(x):
        if parent[x] != x:
            parent[x] = find(parent[x])
        return parent[x]

    def unite(a, b):
        pa = find(a)
        pb = find(b)
        if pa != pb:
            parent[pa] = pb

    edges.sort(key=lambda x: x[2])
    mst = 0

    for u, v, w in edges:
        if find(u) != find(v):
            mst += w
            unite(u, v)

    return mst


if __name__ == "__main__":
    print("\n---- SMART CITY ROAD NAVIGATION SYSTEM ----\n")

    # Graph with 5 nodes
    g = Graph(5)
    g.add_edge(0, 1, 4)
    g.add_edge(0, 2, 1)
    g.add_edge(2, 1, 2)
    g.add_edge(1, 3, 1)
    g.add_edge(2, 3, 5)
    g.add_edge(3, 4, 3)

    print("Dijkstra from Node 0:")
    print(g.dijkstra(0))

    print("\nFloyd-Warshall Matrix:")
    fw = g.floyd_warshall()
    for row in fw:
        print(row)

    print("\nBuilding AVL Tree for Zones:")
    avl = AVLTree()
    root = None
    root = avl.insert(root, 10, "Commercial")
    root = avl.insert(root, 20, "Residential")
    root = avl.insert(root, 5, "Industrial")
    root = avl.insert(root, 4, "Green Zone")
    print("AVL Tree constructed successfully!")

    print("\nTopological Sort for One-Way Roads:")
    directed_adj = {0:[1,2], 1:[3], 2:[3], 3:[4], 4:[]}
    print(topological_sort(5, directed_adj))

    print("\nMinimum Spanning Tree Costs:")
    edges = [(0,1,4),(0,2,1),(2,1,2),(1,3,1),(2,3,5),(3,4,3)]
    print("Prim's:", prims(g))
    print("Kruskal's:", kruskal(5, edges))
