class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = []
        d = {}
        for s in strs:
            key = "".join(sorted(s))
            if key not in d:
                d[key] = [s]
            else:
                d[key].extend([s])
        for v in d.values():
            res.append(v)
        return res


        
        
        
        