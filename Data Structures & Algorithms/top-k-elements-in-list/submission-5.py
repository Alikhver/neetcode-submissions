class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        #fill dict
        for i in nums:
            frequency[i] = frequency.get(i, 0) + 1
        
        return [k for k, v in sorted(frequency.items(), key=lambda x: x[1], reverse=True)[0:k]]
        

