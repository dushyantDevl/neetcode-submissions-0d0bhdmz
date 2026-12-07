from collections import deque

class Solution:
    def checkIfPrerequisite(self, numCourses, prerequisites, queries):
        adjList = {i: [] for i in range(numCourses)}
        indegree = [0] * numCourses

        for pre, course in prerequisites:
            adjList[pre].append(course)
            indegree[course] += 1

        # allPrereqs[x] = every course that must be taken before x (direct or indirect)
        allPrereqs = [set() for _ in range(numCourses)]
        q = deque(i for i in range(numCourses) if indegree[i] == 0)

        while q:
            pre = q.popleft()

            for course in adjList[pre]:
                allPrereqs[course].add(pre)
                allPrereqs[course] |= allPrereqs[pre]   # inherit pre's prerequisites too

                indegree[course] -= 1
                if indegree[course] == 0:
                    q.append(course)

        return [u in allPrereqs[v] for u, v in queries]