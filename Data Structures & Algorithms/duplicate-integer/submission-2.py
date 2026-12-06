class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        valSet=set()
        for val in nums:
            if val in valSet: return True
            valSet.add(val)
        return False