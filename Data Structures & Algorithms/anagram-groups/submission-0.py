from collections import Counter
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d=defaultdict(list)
        for w in strs:
            s=sorted(w)
            k="".join(s)
            d[k].append(w)
        return list(d.values())
