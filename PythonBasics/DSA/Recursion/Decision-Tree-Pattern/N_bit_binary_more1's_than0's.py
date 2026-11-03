

n=4
def n_bit_binary_more1s_than0s(n,output,ones,zeros):
    
    #base case
    if n==0:
        print(output)
        return

    if n!=0:
        #decision:1 ->the decision for 1 is always taken till n=0.
        n_bit_binary_more1s_than0s(n-1,output+'1',ones+1,zeros)

    if zeros<ones:
        #decision:2 ->the decision for 0 is taken only if the number of 1's is greater than 0's.
        n_bit_binary_more1s_than0s(n-1,output+'0',ones,zeros+1)   

n_bit_binary_more1s_than0s(n,' ',0,0)


    
