class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t): return False

        sCount,tCount={},{}
        for char in range(len(s)):
            sCount[s[char]]=sCount.get(s[char],0)+1
            tCount[t[char]]=tCount.get(t[char],0)+1
        
        for key,val in sCount.items():
            if sCount.get(key) != tCount.get(key): return False
        return True
        