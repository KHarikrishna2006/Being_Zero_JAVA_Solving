class Solution:
    def minMoves(self, nums: List[int]) -> int:
        c=max(nums)
        cc=0
        for i in nums:
            cc+=(c-i)
        return cc
