class Test:
    def Hello(self, a=None, b=None):
        if b is None:
            print("This function is only having 1 argument")
        else:
            print("This function is having 2 arguments")

obj = Test()
obj.Hello(10)
obj.Hello(10,10)

