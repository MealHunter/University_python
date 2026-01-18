#父类方法的重载
class A(object):
    a=1
    def printf(self):
        print("A")

class B(object):
    a=2
    def printf(self):
        print("B")

class C(object):
    a=3
    def printf(self):
        print("C")
class D(A,B,C):
    pass

aa=D()
aa.printf()
print(aa.a)