# class Solution:
#     def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

#         wordTOMp = {}
#         alreadyAdded = {}
#         n = len(strs)
#         for i in strs:
#             newMp = {}
#             for j in i:
#                 newMp[j] = newMp.get(j,0) + 1
#             wordTOMp[i] = newMp
        
#         for idx,i in enumerate(strs):
#             if alreadyAdded.get(i):
#                 continue
#             tmp = wordTOMp[i]
#             j = idx + 1
#             while j < n:
#                 if len(strs[j]) != len(i):
#                     continue
#                     j += 1
#                 kval = strs[j]
#                 allVal = False
#                 for k in kval:
#                     ktmp = tmp.get(k)
#                     if not ktmp:
#                         allVal = True
#                         break
#                     tmp[k] -= 1
#                 if allVal:
#                     continue
#                 io = wordTOMp[i].get("-1",[i])
#                 io.append(kval)
#                 wordTOMp[i]["-1"] = io
#                 alreadyAdded[i] = True
#                 alreadyAdded[kval] = True

#                 j += 1
#         res = []
#         for key, value in wordTOMp.items():
#             v = value.get("-1")
#             if v == None or len(v) <= 0:
#                 continue
#             res.append(v)

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        mp = {}

        for i in strs:
            tmp = ''.join(sorted(i))
            val = mp.get(tmp)
            if val == None:
                val = [i]
            else:
                val.append(i)
            mp[tmp] = val
        res = list( j for j in mp.values())
        return res
            

        