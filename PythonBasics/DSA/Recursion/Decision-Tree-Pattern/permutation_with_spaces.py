

#in this problem we are give a string .
#i need to print the output string adding spaces .
#but the decision for first character of string i.e string[0] is simple with no space.

# let "ABC" be the string .
#output will be : ABC , AB_C , A_BC , A_B_C .
#look we do not make decision for A .


string = "ABC"
output = string[0]

def solve(string, output):

    # BASE CASE: No characters left to process.
    if len(string) == 0:
        print(output)
        return

    #decision in this character is done later like add space before or do not add space.
    char = string[0]

    # Choice 1: Add a space before the character.
    solve(string[1:], output + "_" + char)

    # Choice 2: Do not add a space.
    solve(string[1:], output + char)


solve(string[1:], output)

    




 