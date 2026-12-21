from collections import deque

class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        seen = set()
        stk = []
        stk.append((0,-1))  # store (node, parent)
        treeMap = defaultdict(list)
        for edge in edges:
            scr, end = edge
            treeMap[scr].append(end)
            treeMap[end].append(scr)

        while stk:
            curr, parent = stk.pop()
            if curr in seen:
                return False
            seen.add(curr)

            for nei in treeMap[curr]:
                if nei == parent:
                    continue
                stk.append((nei,curr))
        
        if len(seen) == n:
            return True
        else:
            return False

