class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        for e in s:
            if e not in s_dict:
                s_dict[e] = 1
            else:
                s_dict[e] += 1 
        t_dict = {}
        for e in t:
            if e not in t_dict:
                t_dict[e] = 1
            else:
                t_dict[e] += 1 
        return s_dict == t_dict