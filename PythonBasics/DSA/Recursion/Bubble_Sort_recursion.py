
arr = [5, 4, 3, 2, 1]

def bubble_sort(arr, n, index=0):

    # Base case
    if n <= 1:
        return

    # If one pass is complete, start the next pass
    if index == n - 1:
        bubble_sort(arr, n - 1, 0)
        return

    # Compare and swap neighboring elements
    if arr[index] > arr[index + 1]:
        arr[index], arr[index + 1] = arr[index + 1], arr[index]

    # Continue the current pass
    bubble_sort(arr, n, index + 1)


bubble_sort(arr, len(arr))
print(arr)
