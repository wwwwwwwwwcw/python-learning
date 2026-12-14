import turtle as t


t.speed(5)
t.pensize(2)
t.color("blue")

for i in range(12):
    t.forward(100) 
    t.backward(100)
    t.right(30)
t.done()