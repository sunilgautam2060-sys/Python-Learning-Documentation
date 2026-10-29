

def print_function(n):
    
    if n==1:
        print(1,end=" ")
        return
    
    print_function(n-1)
    print(n,end=" ")    
    

print_function(5)


