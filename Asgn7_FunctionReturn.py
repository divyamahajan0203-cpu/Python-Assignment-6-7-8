def Outer():
    def Inner():
        print("Inside Inner function")
    return Inner
Result = Outer()
Result()    