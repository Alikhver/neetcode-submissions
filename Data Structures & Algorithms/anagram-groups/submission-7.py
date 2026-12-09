class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        strs_to_counters_dict = {}

        for s in strs:
            occ_array = [0] * 26

            for c in s:
                c = ord(c) - ord('a')
                occ_array[c] += 1

            strs_to_counters_dict.setdefault(tuple(occ_array), []).append(s)

        return [v for v in strs_to_counters_dict.values()]
        
