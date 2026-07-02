class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        tCount = {}
        for i in t:
            tCount[i]=tCount.get(i,0)+1
        print(tCount)

        for i in s:
            res = tCount.get(i)
            if not res:
                return False
            tCount[i] = res - 1
        return True


        