class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        coun={}
        for num in arr:
            if num in coun:
                coun[num]=coun[num]+1
            else:
                coun[num]=1
        occur=set(coun.values())
        return len(occur)==len(coun)
