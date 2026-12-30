from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)

        distinct = []

        for s in arr:
            if freq[s] == 1:
                distinct.append(s)

        if len(distinct) >= k:
            return distinct[k - 1]

        return ""