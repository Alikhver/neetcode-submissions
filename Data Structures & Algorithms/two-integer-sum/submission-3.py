class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        occurences = {}

        for i in range(len(nums)):
            occurences.setdefault(nums[i], []).append(i)

        print(occurences)

        for k, v in occurences.items():
            complement = target - k
            if complement in occurences:
                if complement == k and len(occurences[k]) > 1:
                    return occurences[k][:2]
                elif complement != k:
                    return [v[0], occurences[complement][0]]
            

        return [-1, -1]
            