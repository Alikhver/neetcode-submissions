class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = sorted([(el, i) for i, el in enumerate(nums)])

        for pairs_i, (el, i) in enumerate(pairs):
            complement_idx = self.findComplementIndex(pairs, target - el, start=pairs_i + 1)

            if complement_idx != -1:
                return sorted([complement_idx, i])

        return []

    def findComplementIndex(self, pairs, complement, start) -> int:
        left, right = start, len(pairs) - 1
        
        while left <= right:
            pivot = (left + right) // 2
            pivot_element = pairs[pivot][0]

            if pivot_element > complement:
                right = pivot - 1
            elif pivot_element < complement:
                left = pivot + 1
            else:
                return pairs[pivot][1]
            
        return -1

            
