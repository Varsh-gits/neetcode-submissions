class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        l=[]
        for i in range(len(nums)):
            c=1
            for j in range(len(nums)):
                if i!=j:
                    c*=nums[j]
            l.append(c)
        return l