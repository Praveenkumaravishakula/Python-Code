class Point:    # class
    def __init__(self, x, y):  # constructor
        self.x = x
        self.y = y
        pass

    def move(self):   # Method
        print("move")

    def draw(self):
        print("draw")


Point = Point(10, 20)  # Object with passing arguments to its constructor methos
print(Point.x)
