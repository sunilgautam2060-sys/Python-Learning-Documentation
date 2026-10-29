

string = "aab"
dictionary={}

def power_sets(string, output):

    if len(string) == 0:
        if output == "":
            print('" "',end=" ")
                   
        else:
            if output not in dictionary:
                dictionary[output]=1
        return  # Stop when the string is empty

    # Take the first character.
    character = string[0]

    # Choice 1: Exclude the character.
    output1=output
    power_sets(string[1:], output1)

    # Choice 2: Include the character.
    output2=output + character
    power_sets(string[1:], output2)


power_sets(string, "")

#this will only prints key of dictionary.
print(*dictionary)

 