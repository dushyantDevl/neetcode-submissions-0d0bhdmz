class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Detect Cycle in graph using Kahn's Algorithm (BFS)
        ## having cycle means we cant finish all the courses
        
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

        return len(topoSort) == numCourses