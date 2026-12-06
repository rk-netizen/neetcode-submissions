class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp=set()
        for val in nums:
            if val in temp: return True
            temp.add(val)
        return False
         