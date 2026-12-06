class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        # nums=[-1]*len(arr)
        # for i in range(len(nums)-1):
        #     nums[i]=max(arr[i+1:len(nums)])
        
        # return nums

        nums=[-1]*len(arr)
        for i in range(len(nums)-1):
            maxVal=-1
            for j in range(i+1,len(nums)):
                maxVal=max(maxVal,arr[j])
            nums[i]=maxVal
        return nums
        