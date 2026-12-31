class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        return list(set.intersection(*map(set, edges)))[0]
