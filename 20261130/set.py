#集合--可变集合set 不可变集合 frozenset
#一、创建{,,,,}  set函数(其他数据类型转换成集合）
# b=set([1,2,3,4,5])
# print(b)

# print(a)
# print(type(a))
#二、增添add update
#a.add(7)

# a.update(b)
# print(a)
#集合运算
#1、并集 | union
# a={1,2,3,4,5,6}
# b={5,6,7,8,9}
# print(a|b)
# print(a.union(b))
#2、交集 & intersection
# print(a&b)
# print(a.intersection(b))


#创建两个集合，第一个集合的元素有A、B、C、D，第二个集合的元素有B、C、F、T、J。
# 1）创建这两个集合；
# 2）向第一个集合里加入元素Z；
# 3）求这两个集合的交集、并集、差集和异或集。
# 1）创建两个集合
set1 = {'A', 'B', 'C', 'D'}
set2 = {'B', 'C', 'F', 'T', 'J'}

print("集合1:", set1)
print("集合2:", set2)

# 2）向第一个集合里加入元素 Z
set1.add('Z')
print("加入Z后集合1:", set1)

# 3）求交集、并集、差集和异或集
print("交集:", set1 & set2)          # 也可以用 set1.intersection(set2)
print("并集:", set1 | set2)          # 也可以用 set1.union(set2)
print("差集(set1 - set2):", set1 - set2)   # 也可以用 set1.difference(set2)
print("异或集:", set1 ^ set2)        # 也可以用 set1.symmetric_difference(set2)