class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        nums=[-1]*len(arr)
        for i in range(len(nums)-1):
            nums[i]=max(arr[i+1:len(nums)])
        
        return nums
        