def func(x, *args):
	print(x)
	print(args)

func(1, 2, 3, 4)

"""结果分析"""
# x引用了1，后面的2,3,4三个对象被参数args引用，
# 并被收集到了一个元组中。

def foo(**kwargs): 
# **kwargs 收集的是具有映射关系的参数，最终，将
# 所有参数收集到字典对象中，并用 kwargs 引用
	print(kwargs)

foo(a = 1, b = 2, c = 3)

# 让收集到的内容更广泛
def bar(x, *args, **kwargs):
	print(x)
	print(args)
	print(kwargs)

bar(2, "Python", "pascal", name = "python")

