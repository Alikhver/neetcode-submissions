class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}

        #fill dict
        for i in nums:
            frequency[i] = frequency.get(i, 0) + 1

        pairs = self.custom_sort(list(frequency.items()), self.compare_pairs)
        return [num for num, _ in pairs][:k]


    def custom_sort(self, pairs, compare):
        if len(pairs) <= 1:
            return pairs

        start, end = 0, len(pairs) - 1

        mid_idx = (start + end) // 2
        pivot = pairs[mid_idx]

        left_list, right_list, mid_list = [], [], [pivot]

        for cur_idx in range(start, end + 1):
            if mid_idx == cur_idx:
                continue

            pair = pairs[cur_idx]
            cmp = compare(pair, pivot)
            if cmp > 0:
                left_list.append(pair)
            elif cmp < 0:
                right_list.append(pair)
            else:
                mid_list.append(pair)
                
        return self.custom_sort(left_list, compare) + mid_list + self.custom_sort(right_list, compare)
                    
    def compare_pairs(self, a: tuple, b: tuple) -> int:
        if a[1] > b[1]:
            return 1
        elif a[1] < b[1]:
            return -1
        else:
            return 0