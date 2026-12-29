class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = set()
        nums.sort()

        for i, el in enumerate(nums):
            l, r = i + 1, len(nums) - 1

            complement = 0 - el
            while l < r:
                
                if nums[l] + nums[r] > complement:
                    r -= 1
                elif nums[l] + nums[r] < complement:
                    l += 1
                else:
                    result.add((el, nums[r], nums[l]))
                    l += 1
                    r -= 1

        return [[a, b, c] for a, b, c in result]
