class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hst = set()
        for num in nums:
            if num in hst:
                return True
            hst.add(num)
        return False