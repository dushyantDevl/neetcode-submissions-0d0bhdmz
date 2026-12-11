class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        E = len(edges)
        dsu = DSU(E)

        for u,v in edges:
            # If u and v are already in the same component, adding this edge creates a cycle.
            if not dsu.unionBySize(u, v):
                return [u,v]

        return []

# Disjoint Set Union Data Structure Class
class DSU:
    def __init__(self, noOfNodes:int) -> None:
        self.size = [1] * (noOfNodes+1)
        self.parent = [i for i in range(noOfNodes+1)]

    def rootParentNode(self, node:int) -> int:
        if node != self.parent[node]:
            self.parent[node] = self.rootParentNode(self.parent[node])
        return self.parent[node]

    def unionBySize(self, a:int, b:int) -> bool: # return True if a & b are of different component
        aParent, bParent = self.rootParentNode(a), self.rootParentNode(b)

        if aParent == bParent:
            return False

        if self.size[aParent] > self.size[bParent]:
            self.parent[bParent] = aParent
            self.size[aParent] += self.size[bParent]
        else:
            self.parent[aParent] = bParent
            self.size[bParent] += self.size[aParent]
        
        return True