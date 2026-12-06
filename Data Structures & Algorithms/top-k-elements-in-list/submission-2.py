class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for val in nums:
            # val->freq
            count[val]=count.get(val,0)+1
        

        arr=[[] for _ in range(len(nums)+1)]
        for key,val in count.items():
            # fre->val
            arr[val].append(key)
        
        ans=[]
        for i in range(len(arr)-1,-1,-1):
            for j in arr[i]:
                if len(ans) <k:
                    ans.append(j)
        return ans


        