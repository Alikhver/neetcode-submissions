class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        c_dict = {}
        
        for c in s:
            c_dict[c] = c_dict.get(c, 0) + 1
        
        t_dict = {}
        for c in t:
            t_dict[c] = t_dict.get(c, 0) + 1

        for k, v in c_dict.items():
            if v != t_dict.get(k, 0):
                return False
        
        return True