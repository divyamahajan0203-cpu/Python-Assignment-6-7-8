def Fun1():
    X = 20
    return X


def Fun2():
    X = 40
    Y = 50
    return X,Y

def Fun3():
    print("Inside Function")
    return

print(Fun1())
print(Fun2())
print(Fun3())