class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def cnt(s):
            sc = {}
            for i in s:
                val = sc.get(i)
                if val == None:
                    val = 1
                else:
                    val += 1
                sc[i] = val
            return sc
        
        return cnt(s) == cnt(t)
        
        
        
        
        