class MinStack:

    def __init__(self):
        self.stack=[]
        self.minStack=[]
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.stack and not self.minStack:
            self.minStack.append(val)
        elif self.stack and self.minStack:
            minVal = min(val,self.minStack[-1])
            # self.minStack.pop()
            self.minStack.append(minVal)


        

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        if self.stack:
            minVal = min(self.stack[-1],self.minStack[-1])
            self.minStack.append(minVal)
        else:
            self.minStack.append(minVal)
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
        # minVal=self.stack[0]
        # for val in self.stack:
        #     minVal = min(minVal,val)
        # return minVal
        return self.minStack[-1]


        
