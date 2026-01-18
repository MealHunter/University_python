#python单一继承
class TestA(object):
    a=0
    def printf(self):
        print("this is TestA")

class TestB(TestA):
    b=3
    def printf(self):
        print("this is TestB")
    def printA(self):
        TestA.printf(self)

bb=TestB()
print(bb.a)
print(bb.b)

bb.printf()
bb.printA()

class TestB(TestA):
    bb=3
    def printf(self):
        print("this is TestB")
    def printA(self):
        super(TestB, self).printf()

bb.printA()