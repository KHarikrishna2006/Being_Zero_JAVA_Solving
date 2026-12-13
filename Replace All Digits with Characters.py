class Solution:
    def replaceDigits(self, s: str) -> str:
        ss=""
        for i in range(len(s)):
            if s[i].isdigit():
                k=s[i-1]
                ii=int(s[i])
                ss+=chr(ord(k)+ii)
                continue
                # ss+=(k+ii)
            ss+=s[i]
        return ss
        
