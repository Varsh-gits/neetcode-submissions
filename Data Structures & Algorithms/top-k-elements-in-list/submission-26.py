from collections import Counter
'''class Solution:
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
               
                
        return l'''
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c, in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res


