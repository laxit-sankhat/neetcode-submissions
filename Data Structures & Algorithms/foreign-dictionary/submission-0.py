from collections import defaultdict, deque

class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        graph = defaultdict(set)
        indegree = {char: 0 for word in words for char in word}

        # Build graph
        for i in range(len(words) - 1):

            word1 = words[i]
            word2 = words[i + 1]

            min_len = min(len(word1), len(word2))

            found_difference = False

            for j in range(min_len):

                if word1[j] != word2[j]:

                    if word2[j] not in graph[word1[j]]:
                        graph[word1[j]].add(word2[j])
                        indegree[word2[j]] += 1

                    found_difference = True
                    break

            # Invalid prefix case
            if not found_difference and len(word1) > len(word2):
                return ""

        # Topological sort
        queue = deque()

        for char in indegree:
            if indegree[char] == 0:
                queue.append(char)

        result = []

        while queue:

            char = queue.popleft()
            result.append(char)

            for neighbor in graph[char]:

                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Cycle detected
        if len(result) != len(indegree):
            return ""

        return ''.join(result)