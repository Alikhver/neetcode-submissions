class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_products = [0] * len(nums)
        postfix_products = [0] * len(nums)

        #count prefixes
        prefix = 1
        for i, el in enumerate(nums):
            prefix_products[i] = prefix
            prefix *= el
        
        postfix = 1
        for i in range(len(nums) - 1, -1, -1):
            postfix_products[i] = postfix

            postfix *= nums[i]

        result = [0] * len(nums)
        for i in range(len(nums)):
            result[i] = prefix_products[i] * postfix_products[i]
        
        return result