class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_dict = {}
        for e in s:
            s_dict[e] = 1 + s_dict.get(e,0)
        t_dict = {}
        for e in t:
            t_dict[e] = 1 + t_dict.get(e,0)
        return s_dict == t_dict