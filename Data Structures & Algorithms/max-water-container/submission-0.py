class Solution:
    def maxArea(self, heights: List[int]) -> int:
        area=0
        left=0
        right=len(heights)-1
        for i in range(len(heights)):
            area=max(area,((right-left)* min(heights[left],heights[right])))
            if heights[left]>heights[right]: right-=1
            else: left+=1
        return area        