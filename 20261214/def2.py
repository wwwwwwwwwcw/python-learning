def he(a = 1, b = 100):
    s = 0
    for i in range(a, b + 1):  # 加 1 使得区间包含 b
        s = s + i
    print(s)
he()