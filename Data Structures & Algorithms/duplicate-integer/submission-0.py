class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        temp=set()
        for ele in nums:
            if ele in temp: return True
            temp.add(ele)
        return False
         