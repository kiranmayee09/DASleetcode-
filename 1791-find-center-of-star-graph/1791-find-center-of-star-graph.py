class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        """ a, b = edges[0]
        if a in edges[1]:
            return a
        return b 

        freq = {}

        for u, v in edges:
            freq[u] = freq.get(u, 0) + 1
            freq[v] = freq.get(v, 0) + 1

        return max(freq, key=freq.get) 

        if edges[0][0] == edges[1][0] or edges[0][0] == edges[1][1]:
            return edges[0][0]
        
        return edges[0][1] """

        return (set(edges[0]) & set(edges[1])).pop()