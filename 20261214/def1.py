def bmi(name, height, weight):
    # 计算BMI值
    a = weight / height / height
    
    # 判断并打印状态
    if a < 18.5:
        print('偏低')
    elif a < 24.9:
        print('正常')
    else:
        print('偏高')
        
    # 打印名字和计算结果（注意：要和上面的 if/elif/else 对齐）
    print(name, '的bmi为', a)

# 正确调用函数（不要加 name: 等参数提示）
bmi('张三', 1.8, 70)