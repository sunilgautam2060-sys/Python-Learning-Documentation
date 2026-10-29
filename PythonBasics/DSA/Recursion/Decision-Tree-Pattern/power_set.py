

string="ab"
initial_output=""

def power_set(string,output):

    if len(string)==0:
        if output=="":
            print("{}")
        else:
            print('{' + output + '}')   
        return

    # Decision on  first character.
    decision_on=string[0]

    # Choice 1: Exclude the character.
    power_set(string[1:],output)     

    # Choice 2: Include the character.
    power_set(string[1:],output+decision_on) 


power_set(string,initial_output)    