


stack = [1, 2, 3, 4, 5, 6, 7]
k=3

def remove_kth_element_from_stack(stack,n=1):

    # BASE CASE:
    # If k == 1, we have reached the kth element from the top.
    # Remove it and stop this recursive call.
    if n== k:
        stack.pop()
        return

    # Save and remove the current top element.
    top_item = stack.pop()

    # HYPOTHESIS:
    # Assume recursion removes the kth element from the smaller stack.
    remove_kth_element_from_stack(stack, n+1)

    # INDUCTION:
    # Restore the saved elements in their original order.
    stack.append(top_item)


remove_kth_element_from_stack(stack)

print(stack)
