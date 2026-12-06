class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapValToIndx={}
        for indx in range(0,len(nums)):
            diff=target-nums[indx]
            if diff in mapValToIndx:
                return [mapValToIndx[diff],indx]
            mapValToIndx[nums[indx]] = mapValToIndx.get(nums[indx],indx)