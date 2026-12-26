class fraction:

    def __init__(self):
        self.__numerator=None
        self.__denominator=None

    def set_fraction(self,numerator,denominator):
        if isinstance(numerator,int):
            self.__numerator=numerator
        if isinstance(denominator,int) and denominator!=0:
            self.__denominator=denominator

    def get_fraction(self):
        return self.__numerator,self.__denominator

    def add(self,other):
        num=self.__numerator*other.__denominator + other.__numerator*self.__denominator
        den=self.__denominator*other.__denominator
        f=fraction()
        f.set_fraction(num,den)
        return f

    def subtract(self,other):
        num=self.__numerator*other.__denominator - other.__numerator*self.__denominator
        den=self.__denominator*other.__denominator
        f=fraction()
        f.set_fraction(num,den)
        return f

    def multiply(self,other):
        num=self.__numerator*other.__numerator
        den=self.__denominator*other.__denominator
        f=fraction()
        f.set_fraction(num,den)
        return f

    def divide(self,other):
        num=self.__numerator*other.__denominator
        den=self.__denominator*other.__numerator
        f=fraction()
        f.set_fraction(num,den)
        return f

    def __truediv__(self,other):
        num=self.__numerator*other.__denominator
        den=self.__denominator*other.__numerator
        f=fraction()
        f.set_fraction(num,den)
        return f

    def __str__(self):
        return "{}/{}".format(self.__numerator,self.__denominator)


f1=fraction()
f1.set_fraction(1,2)
f2=fraction()
f2.set_fraction(3,4)
print("f1 =",f1)
print("f2 =",f2)
print("add =",f1.add(f2))
print("subtract =",f1.subtract(f2))
print("multiply =",f1.multiply(f2))
print("divide =",f1.divide(f2))
print("divide using / =",f1/f2)
