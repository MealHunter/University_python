#python的多重继承
class A(object):
    def printf(self):
        print("A")

class B(object):
    def printtf(self):
        print("B")

class C(A,B):
    def printf(self):
        print("c")
        print(A.printf(self))
        print(B.printtf(self))

bb=C()
bb.printf()