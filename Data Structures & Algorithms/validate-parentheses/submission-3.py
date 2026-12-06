class Solution:
    def isValid(self, s: str) -> bool:
        # ([)] -> not valid
        # ()[] -> valid
        # space complexity O(N) ; N is no of opening brackets stored in stack array
        #  worst case s string contains all opening brackets
        # time complexity O(N); N is no of char being iterated in string s
        openToClose = {')':'(','}':'{',']':'['}
        stack=[]

        # input: []
        for char in s:
            # encounters closing bracket
            if char in openToClose:
                if not stack or stack[-1] != openToClose[char]:
                    return False
                else:
                    stack.pop()

            # encounters opening bracket
            else:
                stack.append(char)

        return not stack
        