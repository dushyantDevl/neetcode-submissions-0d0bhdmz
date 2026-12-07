class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # a tree on n nodes has exactly n - 1 edges
        if len(edges) != n - 1: return False

        adjList = {i:[] for i in range(n)}

        for u,v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        # Valid Graph Tree is graph with no cycle and has all connected components

        visited = [False] * n
        
        # Using BFS
        q = deque([(0, -1)])
        visited[0] = True

        while q:
            node, parent = q.popleft()

            for neighbor in adjList[node]:
                if neighbor == parent:
                    continue
                if visited[neighbor]: # visited and not the parent -> cycle
                    return False
                
                visited[neighbor] = True
                q.append((neighbor, node))


        return False not in visited