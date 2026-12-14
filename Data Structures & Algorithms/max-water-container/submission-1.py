class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # formula: (height2 - height1) * min(height1, height2)

        maxh = 0
        n = len(heights)

        l = 0
        r = n - 1

        while l < r:
            volume = (r - l) * min(heights[l], heights[r])
            if volume > maxh: maxh = volume

            if heights[l] < heights[r]:
                l += 1
            elif heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
                r -= 1
        
        return maxh