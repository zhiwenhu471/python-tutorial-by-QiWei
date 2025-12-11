class Bar:
	def __init__(self, a):
		print("__init__ is called.")
		self.a = a
		print("self is ", self)

b = Bar("python")
print(b.a)
print()

class Foo:
	def __new__(cls, *args, **kwargs):
		print("__new__ is called.")
		print("cls is called.")
		print(args)
		print(kwargs)


Foo()
Foo("python", "rust", name="hu zhiwen", city="changsha")

print()
print(dir(None)) # 在python中，None也是对象

