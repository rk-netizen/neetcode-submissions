class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # read char from left to right
        # when encountered a number, add to stack
        # if operator comes, pop from stack twice
        # apply operator to those poped numbers
        # then append to stack
        # NOTE: convert a '2'(string-number) to number

        stack=[]
        for token in tokens:
            if token == '+':
                stack.append(stack.pop() + stack.pop()) 
            elif token == '-':
                a,b = stack.pop(),stack.pop()
                stack.append(b-a)
            elif token == '/':
                a,b = stack.pop(),stack.pop()
                stack.append(int(b/a))
            elif token == '*':
                stack.append(stack.pop() * stack.pop())
            else: stack.append(int(token))
        return stack[0]
        