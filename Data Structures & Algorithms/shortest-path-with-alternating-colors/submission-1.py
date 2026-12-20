
class Solution:
    def shortestAlternatingPaths(self, n: int, redEdges: List[List[int]], blueEdges: List[List[int]]) -> List[int]:
        answer= [-1 for _ in range(n)]
        
        redMap , blueMap = defaultdict(list), defaultdict(list)
         
        for src, dst in redEdges:
            redMap[src].append(dst)

        for src, dst in blueEdges:
            blueMap[src].append(dst)

        q = deque()
        q.append((0,0, None)) # [node, length, prev_edge_color]
        visit = set()
        visit.add((0, None))
        while q:
            node, length, edgeColor = q.popleft()
            if answer[node] == -1:
                answer[node] = length
            
            if edgeColor != "RED":
                for nei in redMap[node]:
                    if (nei, "RED") not in visit:
                        visit.add((nei, "RED"))
                        q.append([nei, length + 1, "RED"])
            
            if edgeColor != "BLUE":
                for nei in blueMap[node]:
                    if (nei, "BLUE") not in visit:
                        visit.add((nei, "BLUE"))
                        q.append([nei, length + 1, "BLUE"])
        return answer

        


        


    
