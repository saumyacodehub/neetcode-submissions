class Solution:
    def dailyTemperatures(self, tmp: List[int]) -> List[int]:
        
        ans = [0] * len(tmp)
        stack = []
        for idx, ele in enumerate(tmp):
            while stack and ele > stack[-1][0]:
                ele2, idx2 = stack.pop()
                dif = idx - idx2
                ans[idx2] = dif
            stack.append([ele,idx])
        
        return ans
