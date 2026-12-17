class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0 or len(nums) == 1:
            return len(nums)
        
        nums.sort()
        print(nums)

        slow, fast = 0, 1
        prev = nums[0]

        max_length = 1
        while fast < len(nums):
            cur = nums[fast]

            if prev == cur:
                slow += 1
            elif prev + 1 != cur:
                max_length = max(max_length, fast - slow)
                slow = fast
                prev = cur
            else:
                prev = cur

            fast += 1
        
        max_length = max(max_length, fast - slow)

        return max_length

