"Method Overloading in Python"
"Method overloading means having multiple methods with the same name but different parameters."
"Python does not support traditional method overloading like Java or C++."

class Calculator:

    def add(self, a, b):
        return a + b

    def add(self, a = None, b = None, c = None):
        return a + b + c

c = Calculator()
print(c.add(10, 20))

"It will call second fuction it will ignore first function"







    



