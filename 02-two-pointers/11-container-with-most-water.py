class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right =len(height)- 1
        maxarea = 0
        for i in range(len(height)-1):
            width=right - left
            h =min(height[left], height[right])
            area = width*h
            maxarea=max(maxarea, area)
            if height[left] < height[right]:
                left=left +1
            else:
                right=right- 1
        return maxarea
