print(hasattr(list, '__iter__')) # 判断一个对象是否可迭代

lst = [1, 2, 3, 4]
iter_lst = iter(lst)
print(iter_lst)

# 迭代器对象必须有__next__()方法
# 迭代器比列表节省内存

print(iter_lst.__next__())
print(iter_lst.__next__())
print(iter_lst.__next__())
print(iter_lst.__next__())

print()

iter_lst = iter(lst) # 重新加载了此迭代器对象，指针指向了第一个元素
for i in iter_lst:
	print(i)

print()

print(lst)
import dis # 引入标准库dis，用其观察for循环的细节
dis.dis("for i in lst: pass")

# 一个迭代器对象，必须有__iter__和__next__两个方法

