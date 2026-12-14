import turtle

# 初始设置
turtle.pensize(3)
turtle.speed(5) # 设置绘画速度

# --- 第1步：墙体 ---
# 画一个蓝色的矩形作为墙体
turtle.penup()
turtle.goto(-70, -80)  # 移动到墙体左下角起点
turtle.pendown()
turtle.pencolor("teal") # 设置颜色为蓝绿色
for _ in range(2):
    turtle.forward(140) # 画宽
    turtle.left(90)
    turtle.forward(100) # 画高
    turtle.left(90)

# --- 第2步：屋顶 ---
# 画一个棕色的三角形
turtle.penup()
turtle.goto(-70, 20)   # 移动到墙体左上角
turtle.pendown()
turtle.pencolor("sienna") # 设置颜色为棕褐色
turtle.goto(0, 80)     # 画屋顶左侧斜线
turtle.goto(70, 20)    # 画屋顶右侧斜线
turtle.goto(-70, 20)   # 画屋顶底边

# --- 第3步：门 ---
# 画一个黄色的门
turtle.penup()
turtle.goto(-20, -80)  # 移动到墙体底部中间
turtle.pendown()
turtle.pencolor("orange") # 设置颜色为橙色
for _ in range(2):
    turtle.forward(40) # 门宽
    turtle.left(90)
    turtle.forward(60) # 门高
    turtle.left(90)

# --- 第4步：太阳 ---
turtle.penup()
turtle.goto(108, 70)   # 移动到房子右上方
turtle.pendown()
turtle.pencolor("gold") # 设置颜色为金色（与截图代码一致）
turtle.circle(24)      # 画圆

# 隐藏画笔并保持窗口
turtle.hideturtle()
turtle.done()