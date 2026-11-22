class Solution:
    def checkString(self, s: str) -> bool:
        a=s.count('a')
        return not 'b' in s[:a]
