class Solution:
    def canAliceWin(self, n: int) -> bool:
        if n<10:
            return False
        a=False
        k=10
        while n!=0 and n>=k:
            n-=k
            if a:
                a=False
            else:
                a=True
            k-=1
        return a

        
