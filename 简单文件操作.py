import os
print(os.getcwd())

f = open("raise.txt", "a")
f.write("\nYou will raise me up.")
f.close()

# r 读，文件指针在开始，为默认打开模式
# w 写，若已存在，则覆盖，否则新建
# a 写，若已存在，则指针在文件最后，可以实现向文件中添加新内容，
# 否则新建文件，并实现读写操作
# b 以二进制模式打开，但不单独使用
# x 创建文件，但是如果已经存在，则无法创建

# 读文件
f = open("raise.txt")
print(f.read())

