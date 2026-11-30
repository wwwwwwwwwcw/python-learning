#案例-单词记录本-集合
# 单词记录本有6个功能，每个功能对应编号1-6，用户选择某个功能后程序会执行相应的功能
# 1、查看单词本：展示单词本中全部的单词，若单词本中没有单词，则提示单词本内容为空
# 2、背单词：从单词列表中一次取出一个单词，要求用户输入相应的翻译并判断是否正确
# 3、添加新单词：用户分别输入新的单词和翻译，并提示添加成功
# 4、删除单词：展示单词列表，根据用户输入的单词删除对应的单词
# 5、清空单词本：清空单词本所有的内容
# 6、退出单词本：退出程序，若用户不主动退出，那么可以一直使用单词本
# 单词记录本有6个功能，每个功能对应编号1-6
book = set()  # 用集合保存，每个元素是元组 (单词, 翻译)

print("功能菜单")
print("1：查看单词本")
print("2：背单词")
print("3：添加新单词")
print("4：删除单词")
print("5：清空单词本")
print("6：退出程序")

while True:
    fun_num = input("请输入编号:")

    # 1、查看单词本
    if fun_num == "1":
        if len(book) == 0:
            print("单词本内容为空")
        else:
            print("单词本内容如下：")
            for item in book:
                print(item[0] + "：" + item[1])   # item[0]是单词，item[1]是翻译

    # 2、背单词
    elif fun_num == "2":
        if len(book) == 0:
            print("单词本内容为空，请先添加单词")
        else:
            for item in book:
                answer = input("请写出 " + item[0] + " 的翻译：")
                if answer == item[1]:
                    print("回答正确！")
                else:
                    print("回答错误，正确答案是：" + item[1])

    # 3、添加新单词
    elif fun_num == "3":
        word = input("请输入新的单词：")
        mean = input("请输入该单词的翻译：")
        book.add((word, mean))     # 把单词和翻译打包成元组加入集合
        print("添加成功")

    # 4、删除单词
    elif fun_num == "4":
        if len(book) == 0:
            print("单词本内容为空")
        else:
            print("当前单词列表：")
            for item in book:
                print(item[0])
            word = input("请输入要删除的单词：")
            # 集合不能直接用单词删除，要先找到对应元组
            found = None
            for item in book:
                if item[0] == word:
                    found = item
            if found != None:
                book.remove(found)
                print("删除成功")
            else:
                print("单词本中没有该单词")

    # 5、清空单词本
    elif fun_num == "5":
        book.clear()
        print("单词本已清空")

    # 6、退出程序
    elif fun_num == "6":
        print("已退出单词本")
        break

    else:
        print("输入有误，请输入1-6之间的编号")