class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointer technique
        left=0 # first element
        right=len(numbers)-1 # last element
        # iterate thru array
        while left<right:
            add =numbers[left]+numbers[right]
            #target bigger than sum; move right pointer
            if add >target: right-=1
            # target small; move left pointer
            elif add<target: left+=1
            else: return [left+1,right+1] # 1 indexed array
        