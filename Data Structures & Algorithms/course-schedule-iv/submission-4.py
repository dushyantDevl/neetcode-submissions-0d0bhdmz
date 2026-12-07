class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        # Find Topological Sort order using then check if the queries will be successful or not
        ## WRONG LOGIC ABOVE: u appearing before v in topoSort only means v doesn't have to come first. It 
        ## doesn't mean u leads to v.
        ### Example: numCourses = 2, prerequisites = []. Both nodes have in-degree 0, so topoSort = [0, 1]. 
        ### The query [0, 1] has 0 before 1, so your code says True. The correct answer is False, since 
        ### there's no path from 0 to 1.

        adjList = {i:[] for i in range(numCourses)}
        indegree = [0] * numCourses
        
        for prerequisite, course in prerequisites:
            adjList[prerequisite].append(course)
            indegree[course] += 1

        topoSort, q = [], deque()

        for i in range(numCourses):
            if indegree[i] == 0:
                topoSort.append(i)
                q.append(i)

        while q:
            prerequisite = q.popleft()

            for course in adjList[prerequisite]:
                indegree[course] -= 1
                
                if indegree[course] == 0:
                    topoSort.append(course)
                    q.append(course)

        res = []
        
        for u,v in queries:
            u_i, v_i = topoSort.index(u), topoSort.index(v)
            
            if u_i < v_i:
                res.append(True)
            else:
                res.append(False)

        return res