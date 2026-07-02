class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums = sorted(nums)
        j = 1
        n = len(nums)
        while j < n:
            if nums[j-1] == nums[j]:
                return True
            j += 1
        return False