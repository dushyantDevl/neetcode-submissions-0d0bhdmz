class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 1:
            return [0]

        adjList = {i:[] for i in range(n)}
        for u,v in edges:
            adjList[u].append(v)
            adjList[v].append(u)

        # 1. BFS from a given root to find its height (number of levels)
        def getHeight(root):
            visited = [False]*n
            q = deque([root])
            visited[root] = True
            
            height = -1
            
            while q:
                height += 1

                for _ in range(len(q)):
                    node = q.popleft()
                    
                    for neighbor in adjList[node]:
                        if not visited[neighbor]:
                            visited[neighbor] = True
                            q.append(neighbor)
                
            return height

        # 2. Compute height for every node and track the minimum
        minHeight = float('inf')
        result = []

        for node in range(n):
            h = getHeight(node)
            if h < minHeight:
                minHeight = h
                result = [node]
            
            elif h == minHeight:
                result.append(node)

        return result

