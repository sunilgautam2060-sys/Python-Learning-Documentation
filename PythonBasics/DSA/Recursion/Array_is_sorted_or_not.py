

def is_sorted(arr,i=0):
    #base-case
    if i==len(arr)-1:
        return True
    
    #this logic checks whether i is smaller than i+1? this is heart of sorting.
    if arr[i]>arr[i+1]:
        return False
    
    #recursive call.
    return is_sorted(arr,i+1)

arr=[1,7,3,4,5]
print(is_sorted(arr))
