#ENCAPSULATION(Hide->data.attribute)-------------------------------->>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
#1.public
#2.private->__double undersode-->only works inside the class
#3.protect_single underscode-->works outside the class also


#private example:1
class college:#making values private
    def __init__(self):
        self.name="jmc college"
        self.__place="trichy"#private
        self.__revenue=500000#private
    def cr(self):
        return self.__place,self.__revenue
    #return f"place:{self.__place},revenue:{self.__revenue}"
    #return "place:{},revenur:{}".formate(self.__place,self.__revenue)
co=college()
print(co.name)
print(co.cr())

#private example:2
class college:#making function privare
    def __init__(self):
        self.name="jmc college"
        self.__place="trichy"
        self.__revenue=500000
    def __collegerevenue(self):
        #return "place:{},revenue:{}".format (self.__place,self.__revenue)
        return f"place:{self.__place},revenue:{self.__revenue}"
        #return self.__place,self.__revenue
    def cr(self):
        return self.__collegerevenue()
co=college()
print(co.name)
print(co.cr())

#protected-->can access the outside class also
#comparing public and protected
#code for inside the class
#example 1:
class college:
    def __init__(self):
        self.name="JMC colege"
        self._place="Trichy"
        self._revenue=500000
    def school(self):
        print( self._place,self._revenue)#can give return also
co=college()
co.school()#if use return keyword ->print(co.school())

#code for outside the class
#example 2:
class college:
    def __init__(self):
        self.name="jmc college"
        self._place="Trichy"
        self._revenue=500000
class another(college):
    def fun(self):
        return(self._place,self._revenue)# can use print also
co=another()
#co.fun()
print(co._place)# can access directly also
print(co.fun())

# all 3 together Public , Protected , Private Altogether :
class college_1:
    def __init__(self):
        self.name="xyz"
        self.__place="abc"
        self._revenue=100000
class college_2(college_1):
    def dummy(self):
        print(self._revenue)
        print(self.name)
        print(self.__place)
co=college_2()
co.dummy()
print(co._revenue)
print(co.name)
print(co.__place)
