class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq={}
        for str in strs:
            count=[0]*26
            for char in str:
                count[ord(char)-ord('a')]+=1
            if tuple(count) in freq:
                freq[tuple(count)].append(str)
            else:
                freq[tuple(count)] = [str]
        return freq.values()
        