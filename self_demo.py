class Person:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print("Hi, I am", self.name)


a = Person("Asha")
b = Person("Ravi")

a.introduce()
b.introduce()
print(a.introduce)