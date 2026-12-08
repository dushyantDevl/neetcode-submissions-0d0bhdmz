class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adjList = {i: [] for i in range(numCourses)}

        for pre, course in prerequisites:
            adjList[pre].append(course)


        def dfs(src, dst, visited):
            visited[src] = True

            if src == dst:
                # can reach from source to destination 
                ## -> all prerequisites can be done before taking the course (`dst`)
                return True

            reachable = False
            for adjNode in adjList[src]:
                if not visited[adjNode]:
                    reachable = reachable or dfs(adjNode, dst, visited)

            return reachable
        
        q = len(queries)
        res = [False] * q

        for i in range(q):
            u, v = queries[i][0], queries[i][1]

            visited = [False] * numCourses

            res[i] = dfs(u, v, visited)


        return res