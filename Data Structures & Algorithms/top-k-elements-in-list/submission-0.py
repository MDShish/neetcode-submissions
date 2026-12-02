class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import Counter
        dct = Counter(nums).most_common(k)
        return [num for num, count in dct]