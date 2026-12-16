#定义一个cat类，为其赋予颜色为白色，眼睛为圆的，猫咪的名字是seven，并定义函数来输出“猫咪的颜色是白色，眼睛是圆的，名字是seven”，以及“猫咪在和人玩耍”
class Cat:
    def __init__(self, color, eye, name):
        self.color = color
        self.eye = eye
        self.name = name
    def play(self):
        print("猫咪的颜色是%s，眼睛是%s，名字是%s" % (self.color, self.eye, self.name))
        print("猫咪在和人玩耍")
p1 = Cat("白色", "圆", "seven")
p1.play()