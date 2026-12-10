class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        dsu = MyDSU(n)

        for a,b in edges:
            dsu.unionBySize(a,b)

        res = 1

        # No. of ultimate Parent in the dsu.parent list will be the total number of Components in graph
        for i in range(1, n):
            if dsu.parent[i-1] != dsu.parent[i]:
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