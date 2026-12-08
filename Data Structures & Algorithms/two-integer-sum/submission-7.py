class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums = sorted([(el, i) for i, el in enumerate(nums)])

        left, right = 0, len(nums) - 1


        while left < right:
            sum = sorted_nums[left][0] + sorted_nums[right][0]

            if sum > target:
                right -= 1
            elif sum < target:
                left += 1
            else:
                a, b = sorted_nums[left][1], sorted_nums[right][1]
                return [min(a,b), max(a,b)]

        return []
            
