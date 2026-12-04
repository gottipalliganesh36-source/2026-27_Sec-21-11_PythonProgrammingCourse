class Demo:
    college = "NRIU"

    def __init__(self, name):
        self.name = name
        print("Instance:", self.name)

    @classmethod
    def show_college(cls):
        print("Class:", cls.college)

    @staticmethod
    def info():
        print("Static: utility message")

obj = Demo("Anu")
obj.__init__("Anu")
Demo.show_college()
Demo.info()