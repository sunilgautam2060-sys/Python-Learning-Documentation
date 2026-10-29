

string="ab"
output=" "

def solve(string,output):

    #Base-case.
    if len(string)==0:
        print(output)
        return

    char=string[0]

    #decision-1 :
    solve(string[1:],output+char)
    #decision-2:
    solve(string[1:],output+char.upper())

solve(string,output)

