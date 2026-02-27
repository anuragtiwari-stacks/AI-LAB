class Encapsulation:
    def __init__(self):
        self.originalValue = 10

    def Value(self):
        return self.originalValue

    def setValue(self, newValue):
        self.originalValue = newValue


obj = Encapsulation()
print(obj.Value())

obj.setValue(50)
print(obj.Value())
