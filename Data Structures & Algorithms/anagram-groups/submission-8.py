class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}

        for word in strs:
            occ_array = [0] * 26

            for c in word:
                idx = ord(c) - ord('a')
                occ_array[idx] += 1

            groups.setdefault(tuple(occ_array), []).append(word)

        return list(groups.values())