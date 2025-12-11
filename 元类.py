a = 2
print(type(a))

class K():
	pass

k = K()
print(type(k))

# print(help(type)), 查看帮助文档

# type(name, bases, dict) 得到新的数据类型
Foo = type("Foo", (), {})
f = Foo()
print(f.__class__)

# 实例化
type(Foo)
print(Foo.__class__)

# 如果用class关键词自定义一个类，并且这个类继承type类，
# 那么这个新的类就就具有了元类(type)的特征

class Meta(type):
	pass

class Spam(metaclass = Meta): # 声明当前定义的类所使用的元类
	pass

print(Spam.__class__)
print(type(Spam))

s = Spam()
print(s.__class__)
print(s.__class__.__class__)
print()

class AuthorMeta(type):
	def __new__(cls, name, bases, attrs):
		print("AuthorMeta is called.")
		attrs['__author__'] = 'zhiwen hu' # 创建属性并赋值
		return type.__new__(cls, name, bases, attrs)

class Python(metaclass = AuthorMeta):
	def __init__(self, bookname):
		self.bookname = bookname
	def author(self):
		return self.__author__

# 继续把类Python实例化
book = Python("python book")
print(book.bookname)
print(book.author)
print(book.__author__)
print(book.__dict__)
print(Python.__dict__)
print()

class Meta(type):
	def __call__(cls, *args, **kwargs):
		print('__call__ of', cls)
		return type.__call__(cls, *args, **kwargs)

class MyKlass(metaclass = Meta):
	def __init__(self, a, b):
		self.a = a
		self.b = b

foo = MyKlass(1, 2)
print(foo.a)
print()

class Singleton(type):
	instance = {}
	def __call__(cls, *args, **kwargs):
		if cls not in cls.instance:
			cls.instance[cls] = type.__call__(cls, *args, **kwargs)
			return cls.instance

class Spam(metaclass = Singleton):
		pass

x = Spam()
y = Spam()

print(x is y)