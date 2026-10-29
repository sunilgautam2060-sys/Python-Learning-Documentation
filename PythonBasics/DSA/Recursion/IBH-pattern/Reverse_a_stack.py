


stack = [1, 2, 3, 4, 5]

def reverse_a_stack(stack):

    # BASE CASE:
    # A stack with one element is already reversed.
    if len(stack) <= 1:
        return

    # Save and remove the top element.
    stack_top = stack.pop()

    # HYPOTHESIS:
    # Assume recursion reverses the remaining stack.
    reverse_a_stack(stack)

    # INDUCTION:
    # Insert the saved element at the bottom.
    insert_at_bottom(stack, stack_top)


def insert_at_bottom(stack, item):

    # BASE CASE:
    # If the stack is empty, put the item at the bottom.
    if len(stack) == 0:
        stack.append(item)
        return

    # Save and remove the current top element.
    stack_top = stack.pop()

    # Recursively reach the bottom.
    insert_at_bottom(stack, item)

    # Restore the removed element.
    stack.append(stack_top)


reverse_a_stack(stack)
print(stack)
