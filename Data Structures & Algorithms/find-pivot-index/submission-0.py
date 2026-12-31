class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        sum_l = 0
        total_sum = sum(nums)

        for i in range(len(nums)):
            if i > 0:
                sum_l += nums[i - 1]

            sum_r = total_sum - sum_l - nums[i]
            
            if sum_l == sum_r:
                return i
        
        return -1


        