class point:

    def __init__(self):
        self.__x=None
        self.__y=None

    def set_point(self,x,y):
        if isinstance(x,(int,float)):
            self.__x=x
        if isinstance(y,(int,float)):
            self.__y=y

    def get_point(self):
        return self.__x,self.__y

    def distance_from_origin(self):
        return (self.__x**2 + self.__y**2)**0.5

    def __str__(self):
        return "Point({},{})".format(self.__x,self.__y)


class line:

    def __init__(self):
        self.__p1=None
        self.__p2=None

    def set_line(self,p1,p2):
        if isinstance(p1,point):
            self.__p1=p1
        if isinstance(p2,point):
            self.__p2=p2

    def get_line(self):
        return self.__p1,self.__p2

    def slope(self):
        x1,y1=self.__p1.get_point()
        x2,y2=self.__p2.get_point()
        if x2-x1==0:
            return None
        return (y2-y1)/(x2-x1)

    def euclidean_distance(self,p):
        x1,y1=self.__p1.get_point()
        x2,y2=self.__p2.get_point()
        x0,y0=p.get_point()
        return abs((y2-y1)*x0 - (x2-x1)*y0 + x2*y1 - y2*x1) / ((y2-y1)**2 + (x2-x1)**2)**0.5

    def is_point_on_line(self,p):
        x1,y1=self.__p1.get_point()
        x2,y2=self.__p2.get_point()
        x0,y0=p.get_point()
        return (y2-y1)*x0 - (x2-x1)*y0 + x2*y1 - y2*x1 == 0

    def __str__(self):
        return "Line({},{})".format(self.__p1,self.__p2)


p1=point()
p1.set_point(1,2)
p2=point()
p2.set_point(4,6)
p3=point()
p3.set_point(2,3)

l1=line()
l1.set_line(p1,p2)

print("p1 =",p1)
print("p2 =",p2)
print("p3 =",p3)
print("l1 =",l1)
print("distance of p1 from origin =",p1.distance_from_origin())
print("distance of p2 from origin =",p2.distance_from_origin())
print("slope of l1 =",l1.slope())
print("shortest distance from p3 to l1 =",l1.euclidean_distance(p3))
print("is p3 on l1 =",l1.is_point_on_line(p3))
