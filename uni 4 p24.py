class Demo:
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            print("Sum =", a + b + c)
        elif a is not None and b is not None:
            print("Sum =", a + b)
        else:
            print("Invalid input")

obj = Demo()
obj.add(2, 3)
obj.add(2, 3, 4)
