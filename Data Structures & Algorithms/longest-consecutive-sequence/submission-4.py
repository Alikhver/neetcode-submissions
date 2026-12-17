class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums = set(nums)

        if len(nums) == 0 or len(nums) == 1:
            return len(nums)

        max_length = 0
        cur_length = 1
        for el in nums:
            if el - 1 in nums:
                continue

            while el + 1 in nums:
                cur_length += 1
                el += 1

            max_length = max(max_length, cur_length)
            cur_length = 1

        return max_length