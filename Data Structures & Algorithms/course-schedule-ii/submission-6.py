class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Detect Cycle in graph using Kahn's Algorithm (BFS)
        ## having cycle means we cant finish all the courses, so we can just return []
        ## otherwise the valid topoSort order
        
        adjList = {i:[] for i in range(numCourses)}
        inDegree = [0] * numCourses

        # convert the `prerequisites` into a graph mapping of vertices and edges
        for course, prerequisite in prerequisites:
            # assuming a directed edge from prerequisite to course
            adjList[prerequisite].append(course)
            inDegree[course] += 1

        q, topoSort = deque(), []

        for i in range(numCourses):
            if inDegree[i]==0:
                topoSort.append(i)
                q.append(i)

        while q:
            inDegreeZeroNode = q.popleft()

            for node in adjList[inDegreeZeroNode]:
                # since we're kind of removing the inDegreeZeroNode from graph at every step
                # decrease the inDegree of the neighbor node 
                inDegree[node] -= 1

                if inDegree[node] == 0:
                    topoSort.append(node)
                    q.append(node)

        return topoSort if len(topoSort) == numCourses else []