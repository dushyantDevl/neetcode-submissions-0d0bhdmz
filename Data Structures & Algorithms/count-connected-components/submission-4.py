class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = MyDSU(n)

        for a,b in edges:
            dsu.unionBySize(a,b)

        res = 0

        # Count nodes that are their own ultimate parent -> represent number of roots
        for i in range(n):
            if dsu.findUltimateParent(i) == i:
                res += 1

        return res

class MyDSU:
    def __init__(self, n) -> None:
        self.size = [1] * n
        self.parent = [i for i in range(n)]

    def findUltimateParent(self, node) -> int:
        if node == self.parent[node]:
            return node

        self.parent[node] = self.findUltimateParent(self.parent[node])
        return self.parent[node]

    def unionBySize(self, a: int, b: int) -> None:
        a_p, b_p = self.findUltimateParent(a), self.findUltimateParent(b)

        if a_p == b_p:
            return 

        if self.size[a_p] > self.size[b_p]:
            self.parent[b_p] = self.parent[a_p]
            self.size[a_p] += self.size[b_p]

        else:
            self.parent[a_p] = self.parent[b_p]
            self.size[b_p] += self.size[a_p]