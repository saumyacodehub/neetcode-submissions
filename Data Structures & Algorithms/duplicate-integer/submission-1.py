class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dp = {}

        for i in nums:
            if dp.get(i):
                return True
            dp[i] = True
        
        return False