class student:
    def fun1(self, val):
        return val

    def message(self, msg):
        return msg

s = student()
value = input("Enter value: ")
result = s.fun1(value)
final = s.message(result)
print(final)
