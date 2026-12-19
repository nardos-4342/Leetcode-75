class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        for k in range(len(str1), 0, -1):
            xx=str1[:k]
            if len(str1)% k==0 and len(str2) %k==0:
                if xx*(len(str1) //k) ==str1 and xx * (len(str2) //k) ==str2:
                    return xx
        return ""
