class Solution:
    def carFleet(self, target: int, p: List[int], speed: List[int]) -> int:
        mp = {}

        for i,itm in enumerate(p):
            mp[itm] = speed[i]

        p.sort(reverse = True)
        print(p)

        stack = []
        for i in p:
            val = mp[i]
            t = (target - i) / val

            if not len(stack):
                stack.append(t)
            else:
                if stack[len(stack)-1] < t:
                    stack.append(t)
        
        return len(stack)