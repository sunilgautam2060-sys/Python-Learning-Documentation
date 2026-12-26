

#Aggregation in OOP is a "Has-A" relationship where one class contains another class, 
#but both objects can exist independently.
#for example: a customer has a address,but address can exist without customer 
#and customer can exist without address.


class customer:
    #customer class object has name, age, gender and address as attributes
    def __init__(self ):
        self.__name=None
        self.__age=None
        self.__gender=None
        self.__address=None

    #instead of passing the value of attributes while making objects .
    #we defined this role to setter function to set the values of attributes after making objects.
    def setter(self,name,age,gender,addr):
        if isinstance(name,str):
            self.__name=name
        if isinstance(age,int):
            self.__age=age
        if gender=="Male" or gender=="Female":
            self.__gender=gender           
        if isinstance(addr,address):
            self.__address=addr  

    # this function job is to return the details of customer object.
    def get_details(self):
        return self.__name,self.__age,self.__gender,self.__address

    # this function job is to edit the details of customer object.
    #it takes the new details as parameters and set the new values to the attributes of customer object.
    def edit_details(self,new_name,new_age,new_city,new_state,new_country,new_zipcode):
        if isinstance(new_name,str):
            self.__name=new_name

        if isinstance(new_age,int):
            self.__age=new_age

        if isinstance(new_city,str) and isinstance(new_state,str) and isinstance(new_country,str) and isinstance(new_zipcode,int):
            self.__address.set_address(new_city,new_state,new_country,new_zipcode)    
        

    


class address:

    #address class object has city, state, country and zipcode as attributes
    def __init__(self):
        self.__city=None
        self.__state=None
        self.__country=None
        self.__zipcode=None

    #this function job is to set the values of attributes of address object.
    def set_address(self,city,state,country,zipcode):
        if isinstance(city,str):
            self.__city=city
        if isinstance(state,str):
            self.__state=state
        if isinstance(country,str):
            self.__country=country  
        if isinstance(zipcode,int):
            self.__zipcode=zipcode

    #this function job is to return the values of attributes of address object.
    def get_address(self):
        return self.__city,self.__state,self.__country,self.__zipcode   

    


address1=address()
address1.set_address("Devchuli" , "Nawalparasi" , "Nepal" , 33000)
customer1=customer()
customer1.setter("Sunil" , 22 , "Male" , address1)
print(customer1.get_details())
print(address1.get_address())
customer1.edit_details("Suman" , 23 , "Kathmandu" , "Bagmati" , "Nepal" , 44600)
print(customer1.get_details())
print(address1.get_address())
