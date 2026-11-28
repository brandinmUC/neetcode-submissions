class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = [defaultdict(int) for _ in range(0, len(nums) + 1)]
        dp[0][0] = 1 # 0 elements, 0 sum -> 1 way to sum to 0 with first 0 elements

        for i in range(len(nums)):
            for cursum, count in dp[i].items():
                dp[i + 1][cursum + nums[i]] += count
                dp[i + 1][cursum - nums[i]] += count
       
        return dp[len(nums)][target]
        