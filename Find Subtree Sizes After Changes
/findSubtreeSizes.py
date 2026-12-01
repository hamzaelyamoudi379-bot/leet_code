
from typing import List


class Solution:
    def dfs(self, node, children, s, last_see, new_parent):
        chars = s[node]
        previous = last_see.get(chars)

        if previous is not None:
            new_parent[node] = previous

        last_see[chars] = node

        for child in children[node]:
            self.dfs(child, children, s, last_see, new_parent)

        if previous is None:
            last_see.pop(chars)
        else:
            last_see[chars] = previous

    def calculate_size(self, node, children, answer):
        size = 1

        for child in children[node]:
            size += self.calculate_size(child, children, answer)

        answer[node] = size
        return size

    def findSubtreeSizes(self, parent: List[int], s: str) -> List[int]:
        n = len(parent)

        # children = [[] for _ in range(n)]
        childes = []
        for _ in range(n):
            childes.append([])

        for i in range(1, n):
            childes[parent[i]].append(i)

        new_parent = parent.copy()
        last_see = {}

        self.dfs(0, childes, s, last_see, new_parent)

        # final_children = [[] for _ in range(n)]
        final_children = []
        for _ in range(n):
            final_children.append([])

        for i in range(1, n):
            final_children[new_parent[i]].append(i)

        answer = [0] * n

        self.calculate_size(0, final_children, answer)

        return answer


parent = [-1, 0, 0, 1, 1, 1]
s = "abaabc"

t = Solution()

print(t.findSubtreeSizes(parent, s))
