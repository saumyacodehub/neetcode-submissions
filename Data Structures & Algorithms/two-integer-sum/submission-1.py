class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp = {}
        for k,i in enumerate(nums):
            req = target-i
            ans = mp.get(req)
            if ans is not None:
                if k > ans:
                    return [ans,k]
                return [k,ans]
            mp[i]=k
        return []