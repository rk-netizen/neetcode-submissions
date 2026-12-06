class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash={}
        count=[[] for i in range(len(nums)+1)]
        for i in range(len(nums)):
            hash[nums[i]]=hash.get(nums[i],0)+1
        
        for key,val in hash.items():
            count[val].append(key)
        
        ans=[]
        for i in range(len(count)-1,-1,-1):
            for j in count[i]:
                if len(ans)!=k:
                    ans.append(j)
        return ans
        


        