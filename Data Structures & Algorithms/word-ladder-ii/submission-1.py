class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        # Shortest distance (in BFS levels) from beginWord to each word
        dist: Dict[str, int] = {word: float("inf") for word in wordList}
        if endWord not in dist:
            return []

        # Reverse parent edges: next_word -> list of predecessor words at (level - 1)
        parents: Dict[str, List[str]] = defaultdict(list)
        queue = deque([beginWord])
        dist[beginWord] = 0
        level = 0

        while queue:
            level_size = len(queue)
            level += 1  # Distance to words discovered in this BFS layer

            for _ in range(level_size):
                word = queue.popleft()

                # Stop expanding from endWord; shorter/equal paths already found
                if word == endWord:
                    continue

                for j in range(len(word)):
                    prefix, suffix = word[:j], word[j + 1 :]
                    for letter in "abcdefghijklmnopqrstuvwxyz":
                        new_word = prefix + letter + suffix
                        if new_word == word or new_word not in dist:
                            continue

                        if dist[new_word] >= level:
                            parents[new_word].append(word)

                            # Already queued at this shortest level; keep edge, skip re-enqueue
                            if dist[new_word] == level:
                                continue

                            dist[new_word] = level
                            if new_word != endWord:
                                queue.append(new_word)

        ans: List[List[str]] = []
        curr_path = [endWord]

        def dfs(node: str) -> None:
            if node == beginWord:
                ans.append(list(reversed(curr_path)))  # Flip endWord->beginWord path
                return

            for prev_word in parents[node]:
                curr_path.append(prev_word)
                dfs(prev_word)
                curr_path.pop()

        # Only backtrack if endWord was actually reached
        if dist[endWord] != float("inf"):
            dfs(endWord)

        return ans
