class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = {i:[] for i in range(n)}
        for a,b in edges:
            adjList[a].append(b)
            adjList[b].append(a)

        visited = [False] * n

        def bfs(node):
            q = deque([node])
            visited[node] = True

            while q:
                currNode = q.popleft()

                for neighbor in adjList[currNode]:
                    if not visited[neighbor]:
                        q.append(neighbor)
                        visited[neighbor] = True

        res = 0
        for node in range(n):
            if not visited[node]:
                bfs(node)
                res += 1
        
        return res