import heapq
from typing import List


class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        rows, cols = len(heights), len(heights[0])

        # Track the lowest "max-effort" needed to reach each cell.
        dist = [[float("inf")] * cols for _ in range(rows)]
        dist[0][0] = 0

        # Min-heap stores (effort_so_far, row, col) so we always expand
        # the most promising path first (Dijkstra's algorithm).
        pq = [(0, 0, 0)]
        dirs = (-1, 0, 1, 0, -1)

        while pq:
            effort, r, c = heapq.heappop(pq)

            # First time popping the destination gives the optimal bottleneck effort.
            if r == rows - 1 and c == cols - 1:
                return effort

            # Skip stale entries if a better effort was already recorded.
            if effort > dist[r][c]:
                continue

            for i in range(4):
                nr, nc = r + dirs[i], c + dirs[i + 1]
                if 0 <= nr < rows and 0 <= nc < cols:
                    # Path effort is the largest single-step elevation change along it.
                    step_diff = abs(heights[r][c] - heights[nr][nc])
                    new_effort = max(effort, step_diff)

                    if new_effort < dist[nr][nc]:
                        dist[nr][nc] = new_effort
                        heapq.heappush(pq, (new_effort, nr, nc))

        return 0