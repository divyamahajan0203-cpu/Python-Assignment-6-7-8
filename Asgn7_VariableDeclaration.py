def Fun():     # Local  variable declared inside a function
    X = 22
    print(X)    
Fun()



X = 100       # Global variable declared outside a function

def Fun():       
    print(X)

Fun()    
    