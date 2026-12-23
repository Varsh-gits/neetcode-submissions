from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        b=[[] for i in range(len(nums)+1)]
        l=[]
        for n,c in d.items():
            b[c].append(n)
     
        for i in range(len(b)-1,0,-1):
            for j in b[i]:
                l.append(j)
                if len(l)==k:
                    return l
               
                
        return l
