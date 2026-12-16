#自定义一个求平均值的函数avg1，输入一堆数字，输出他们的平均值
def avg1(*args):
    sum = 0
    for i in args:
        sum += i
    print("平均值为：", sum / len(args))
avg1(1, 2, 3, 4, 5)