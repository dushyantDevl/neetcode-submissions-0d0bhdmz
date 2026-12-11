class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n-1: # implies it contains cycle bcoz there's a extra edge which will leads to cycle
            return False

        dsu = DSU(n)

        for u,v in edges:
            if not dsu.unionBySize(u,v): # u & v have same component that means it has cycle
                return False

        return dsu.components == 1
    
# Disjoint Set Union Data Structure Class
class DSU:
    def __init__(self, noOfNodes:int) -> None:
        self.size = [1] * (noOfNodes+1)
        self.parent = [i for i in range(noOfNodes+1)]
        self.components = noOfNodes

    def rootParentNode(self, node:int) -> int:
        if node != self.parent[node]:
            self.parent[node] = self.rootParentNode(self.parent[node])
        return self.parent[node]

    def unionBySize(self, a:int, b:int) -> bool: # return True if a & b are of different component
        aParent, bParent = self.rootParentNode(a), self.rootParentNode(b)

        if aParent == bParent:
            return False

        # since we've to merge node a and b in same component, total number of component will decrease
        self.components -= 1

        if self.size[aParent] > self.size[bParent]:
            self.parent[bParent] = aParent
            self.size[aParent] += self.size[bParent]
        else:
            self.parent[aParent] = bParent
            self.size[bParent] += self.size[aParent]
        
        return True