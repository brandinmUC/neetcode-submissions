class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        tot = sum(nums)

        if len(nums) == 1 or tot % 2 == 1:
            return False

        dp = set()
        dp.add(0)
        target = tot / 2

        for i in range(len(nums) - 1, -1, -1):
            nextdp = set()
            for t in dp: # total in dp
                if (t + nums[i]) == target:
                    return True
                nextdp.add(t + nums[i])
                nextdp.add(t)
            dp = nextdp

        return True if target in dp else False
                