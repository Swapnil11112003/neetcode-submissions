class Solution:
    def trap(self, height: List[int]) -> int:

        max_l, max_r = [0] * len(height), [0] * len(height)
        trap_water = 0

        for i in range(1, len(height)):
            max_l[i] = max(max_l[i - 1], height[i - 1])

        for j in range(len(height) - 2, -1, -1):
            max_r[j] = max(max_r[j + 1], height[j + 1])

        for k in range(len(height)):
            trap_water += max(0, min(max_l[k], max_r[k]) - height[k])

        return trap_water




        
        


        

        