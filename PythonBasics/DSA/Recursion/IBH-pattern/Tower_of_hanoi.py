

count=0
def tower_of_hanoi(n, source, auxiliary, destination):
    
    global count
    # BASE CASE:
    # If there is only one disk, move it directly.
    if n == 1:
        count+=1
        print(source, "->", destination)
        return

    # TASK 1:
    # Move the top n-1 disks from source to auxiliary.
    # Use destination as the temporary rod.
    tower_of_hanoi(n - 1, source, destination, auxiliary)

    count+=1

    # TASK 2:
    # Move the largest remaining disk to destination.
    print(source, "->", destination)

    # TASK 3:
    # Move the n-1 disks from auxiliary to destination.
    # Use source as the temporary rod.
    tower_of_hanoi(n - 1, auxiliary, source, destination)


tower_of_hanoi(3, "A", "B", "C")
print("The total moves is:",count)
