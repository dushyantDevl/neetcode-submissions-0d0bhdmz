class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adjList = {i:[] for i in range(n)}
        for a,b in edges:
            adjList[a].append(b)
            adjList[b].append(a)

        visited = [False] * n

        def dfs(node):
            visited[node] = True

            for neighbor in adjList[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

        ## If all nodes are connected in a undirected graph then we can visit them all using single
        ## dfs traversal, so we just have to find out the how many times the dfs will be called
        ## to traverse each node in the graph, bcoz for a single connected component dfs will 
        ## visit all and mark them visited after that we've to provide the node from different
        ## component to traverse the nodes connected to that different one

        res = 0
        for node in range(n):
            if not visited[node]:
                dfs(node)
                res += 1
        
        return res