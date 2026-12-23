import bisect 

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        for i, n in enumerate(numbers):
            complement = target - n

            idx = bisect.bisect_right(numbers, complement) - 1
            if numbers[idx] == complement and i < idx:
                return [i + 1, idx + 1]
            
        return []


            