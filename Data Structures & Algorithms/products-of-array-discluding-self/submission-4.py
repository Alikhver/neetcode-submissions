class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_products = [0] * len(nums)
        postfix_products = [0] * len(nums)

        prefix, postfix = 1, 1
        left, right = 0, len(nums) - 1

        while left < len(nums) and right >= 0:
            prefix_products[left] = prefix
            postfix_products[right] = postfix

            prefix *= nums[left]
            postfix *= nums[right]

            left += 1
            right -= 1

        

        result = [0] * len(nums)
        for i in range(len(nums)):
            result[i] = prefix_products[i] * postfix_products[i]
        
        return result