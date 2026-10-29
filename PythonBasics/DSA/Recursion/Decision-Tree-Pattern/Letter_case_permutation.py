


input = "a1B2"
output = ""

def solve(input, output):

    # Base case
    if len(input) == 0:
        print(output)
        return

    element = input[0]

    if element.isdigit():
        solve(input[1:], output + element)

    else:
        # Choice 1: lowercase
        solve(input[1:], output + element.lower())

        # Choice 2: uppercase
        solve(input[1:], output + element.upper())

solve(input, output)



    
