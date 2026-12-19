class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels="aeiouAEIOU"
        s=list(s)
        left=0
        right=len(s)-1
        while left<right:
            if s[left] not in vowels:
                left=left+1
            elif s[right] not in vowels:
                right=right-1
            else:
                s[right], s[left]=s[left], s[right]
                left=left+1
                right=right-1
        return "".join(s)
