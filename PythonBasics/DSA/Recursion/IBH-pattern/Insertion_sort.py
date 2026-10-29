

arr = [5, 4, 3, 2, 1]


def insertion_sort(arr):

    # BASE CASE:
    # A list with 0 or 1 element is already sorted.
    if len(arr) <= 1:
        return

    # STEP 1:
    # Save the last element before removing it.
    temp = arr[-1]
    arr.pop()

    # HYPOTHESIS:
    # Assume recursion correctly sorts the smaller list.
    insertion_sort(arr)

    # INDUCTION:
    # Insert the saved element into the sorted list.
    insert(arr, temp)


def insert(arr, temp):

    # BASE CASE:
    # If the list is empty, or temp is >= the last element,
    # append temp at the end of the list.
    if len(arr) == 0 or temp >= arr[-1]:
        arr.append(temp)
        return

    # STEP 1:
    # Save the last element before removing it.
    last_item = arr[-1]
    arr.pop()

    # HYPOTHESIS:
    # Assume recursion inserts temp into the correct position.
    insert(arr, temp)

    # INDUCTION:
    # Restore the removed element after temp is inserted.
    arr.append(last_item)


insertion_sort(arr)
print(arr)





    

