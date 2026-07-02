class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mp = {}

        for idx,i in enumerate(nums):
            mp[i] = idx
        
        for idx,i in enumerate(nums):
            req = target - i
            val = mp.get(req)
            if val == None or idx == val:
                continue
            return [idx,val]
                
        