class Solution:
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zeros= 0
        maxlength = 0
        for right in range(len(nums)):
            if nums[right] == 0:
                zeros=zeros+ 1
            while zeros > 1:
                if nums[left] == 0:
                    zeros=zeros-1
                left=left+1
            maxlength=max(maxlength, right-left+ 1)
        return maxlength-1