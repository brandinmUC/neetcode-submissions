class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = defaultdict(int)
        dp[0] = 1 # 0 elements, 0 sum -> 1 way to sum to 0 with first 0 elements

        for i in range(len(nums)):
            nextDP = defaultdict(int)
            for cursum, count in dp.items():
                nextDP[cursum + nums[i]] += count
                nextDP[cursum - nums[i]] += count
            dp = nextDP
        return dp[target]
