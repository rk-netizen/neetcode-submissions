class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # space complexity o(n) n = no of elemets in arrays 
        # time complexity o(n) n is no of ele in array

        temp=set()

        for num in nums:
            if num in temp: return True
            temp.add(num)
        return False
         