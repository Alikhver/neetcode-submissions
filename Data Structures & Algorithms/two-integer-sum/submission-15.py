class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pairs = sorted([(el, i) for i, el in enumerate(nums)])

        for pairs_i, (el, i) in enumerate(pairs):
            complement_idx = self.findComplementIdx(pairs, target - el, pairs_i + 1)

            if complement_idx != -1:
                return sorted([complement_idx, i])

        return []


    def findComplementIdx(self, pairs, complement, start):
        left, right = start, len(pairs) - 1

        while left <= right:
            pivot = (left + right) // 2
            pivot_el = pairs[pivot][0]

            if pivot_el < complement:
                left += 1
            elif pivot_el > complement:
                right -= 1
            else:
                return pairs[pivot][1]
        
        return -1


