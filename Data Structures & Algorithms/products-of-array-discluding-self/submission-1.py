class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [0] * len(nums)

        all_product = 1
        zeroes_idx = []

        for i, el in enumerate(nums):
            if el != 0:
                all_product *= el
            else:
                zeroes_idx.append(i)
                if len(zeroes_idx) >= 2:
                    return result

        if len(zeroes_idx) != 0:
            result[zeroes_idx[0]] = all_product
            return result

        for i, el in enumerate(nums):
            result[i] = all_product // el
        
        return result