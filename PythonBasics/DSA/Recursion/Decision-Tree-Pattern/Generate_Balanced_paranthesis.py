
output=' '
n=3
def balanced_paranthesis(output,opening=n,closing=n):

    #Base-case
    if opening==0 and closing==0:
        print(output)
        return

    #Recursive-case:1
    if opening is not 0 :
        #decision:1
        balanced_paranthesis(output+'(',opening-1,closing)
    
    #Recursive-case:2
    if closing>opening: 
        #decision:2
        balanced_paranthesis(output+')',opening,closing-1)

balanced_paranthesis(output,opening=n,closing=n) 





