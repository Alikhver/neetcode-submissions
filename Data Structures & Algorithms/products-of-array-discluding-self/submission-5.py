class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_products = [0] * len(nums)
        postfix_products = [0] * len(nums)

        prefix, postfix = 1, 1
        left, right = 0, len(nums) - 1

        result = [0] * len(nums)
        while left < len(nums) and right >= 0:
            prefix_products[left] = prefix
            postfix_products[right] = postfix

            if left >= right:
                result[left] = prefix_products[left] * postfix_products[left]
                result[right] = prefix_products[right] * postfix_products[right]

            prefix *= nums[left]
            postfix *= nums[right]

            left += 1
            right -= 1
        
        return result