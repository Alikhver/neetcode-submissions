class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        dict = {}

        for i in range(len(nums)):
            complement = target - nums[i]

            if complement in dict:
                a, b = i, dict[complement][0]
                return [min(a, b), max(a, b)]

            dict.setdefault(nums[i], []).append(i)
        
        return []