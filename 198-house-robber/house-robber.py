class Solution:
    def rob(self, nums: list[int]) -> int:

        dp = [0]*len(nums)
        dp[0] = nums[0]

        for i in range(1,len(nums)):
            pick = nums[i]+dp[i-2]
            skip = dp[i-1]

            dp[i] = max(skip,pick)
        
        return max(dp)
        