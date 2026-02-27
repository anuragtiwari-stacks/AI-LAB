class Super:
    def fun1(self):
        print("This is function 1 in the Super class.")

class Modified_Super(Super):
    def fun1(self):
        print("This is function 1 in the Modified Super class.")

    def fun2(self):
        print("This is the 2nd function from the Modified Super class")

obj = Modified_Super()
obj.fun1()
