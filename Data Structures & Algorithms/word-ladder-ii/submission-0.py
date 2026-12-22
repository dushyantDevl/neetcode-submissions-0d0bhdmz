class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        word_set = set(wordList)
        if endWord not in word_set:
            return []

        ans: List[List[str]] = []
        queue = deque([[beginWord]])

        while queue:
            level_size = len(queue)
            visited_this_level = set()  # Words reached at the current BFS depth

            for _ in range(level_size):
                curr_path = queue.popleft()
                last_word = curr_path[-1]

                # Generate all single-character mutations
                for i in range(len(last_word)):
                    prefix, suffix = last_word[:i], last_word[i + 1 :]
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        if ch == last_word[i]:
                            continue
                        next_word = prefix + ch + suffix

                        if next_word in word_set:
                            new_path = curr_path + [next_word]
                            visited_this_level.add(next_word)

                            if next_word == endWord:
                                ans.append(new_path)
                            else:
                                queue.append(new_path)

            # Erase after the full level so sibling paths can still use the same words
            word_set -= visited_this_level
            if ans:
                break

        return ans