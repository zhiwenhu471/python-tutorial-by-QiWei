def book(name):
	return f"the name of my book is {name}"

def p_decorate(func):
	def wrapper(name):
		return "<p>{0}<p>".format(func(name))
	return wrapper

my_book = p_decorate(book)
result = my_book("python")
print(result)

# 换一种写法
def p_decorate(func):
	def wrapper(name):
		return "<p>{0}<p>".format(func(name))
	return wrapper

@p_decorate # 装饰器语法糖
def book(name):
	return f"the name of my book is {name}"

result = book("java")
print(result)