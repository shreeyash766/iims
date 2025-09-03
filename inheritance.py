class A:
    def feature1(self):
        print("features 1 working")

    def feature2(self):
        print("features 2 working")


class B(A):
     def feature3(self):
        print("features 1 working")
        
     def feature4(self):
        print("features 4 working")


A1 =  A()

A1.feature1()
A1.feature2()

b1 = B()
b1.feature4()
