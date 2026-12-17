class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]
        ## Leaf node in any tree will always leads to more height as compared to other nodes that near the
        ## center node or center of the tree, so we can choose not to calculate height from those nodes
        ## since we only need the minimum height, So we'll try to go inner or centre are of a tree from 
        ## leaf node, by removing the indegree=1 (means leaf node) node each time

        ## At most only two nodes can have the minimum height, similar to how we only have at most 2
        ## median of any series depending on if the series has odd or even no. of elements, therefore
        ## we can stop when only 1 or 2 nodes are remaining in the graph in the process of removing 
        ## leaf nodes at every step (similar to how Kahn's algorithm works by removing indegree=0 nodes)

        adjList = defaultdict(list)
        indegree = [0]*n
        for u,v in edges:
            indegree[u] += 1
            indegree[v] += 1

            adjList[u].append(v)
            adjList[v].append(u)

        # Push all the leaf nodes in queue first
        q = deque([i for i in range(n) if indegree[i]==1])

        while n > 2:
            noOfLeafNodes = len(q)
            ## since we run bfs from every leaf nodes and remove them on every level, just decrease the 
            ## no. of nodes that are left to traverse from total number of nodes
            n -= noOfLeafNodes
            for _ in range(noOfLeafNodes):
                node = q.popleft()
                for neighbor in adjList[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 1:
                        q.append(neighbor)

        return list(q)
        
