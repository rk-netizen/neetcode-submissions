class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapValueToIndx = {}
        for indx in range(0,len(nums)):
            mapValueToIndx[nums[indx]]=mapValueToIndx.get(nums[indx],indx)

        for indx in range(0,len(nums)):
            diff=target-nums[indx]
            if diff in mapValueToIndx:
                return[indx,mapValueToIndx[diff]]        