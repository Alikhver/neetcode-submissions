class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counters_dict = {}

        for s in strs:
            counters_dict.setdefault(tuple(sorted(s)), []).append(s)
        
        return list(counters_dict.values())