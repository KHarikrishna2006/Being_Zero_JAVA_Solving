class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        n=list(set(nums))
        for i in n:
            if int(str(i)[::-1]) not in n:
                return i
        return -1©leetcode
