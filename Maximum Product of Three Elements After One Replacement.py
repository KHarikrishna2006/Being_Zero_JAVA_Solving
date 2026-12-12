class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l=[abs(i) for i in nums]
        l.sort()
        return l[-1]*l[-2]*10**5
        
