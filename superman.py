# 对象 object
# 状态 state，包括属性和属性值
# 行为 behavior
# 标识 identity，指内存中所创建的对象的地址
# 面向对象程序设计 object-oriented programming, oop

class SuperMan:
	"""
	A class of SuperMan
	"""
	def __init__(self, name): # 初始化方法
		self.name = name
		self.gender = 1
		self.single = False
		self.illness = False

	def nine_negative_kungfu(self): # 普通方法
		return "Ya! You have to die."

zhangsan = SuperMan("zhangsan")
print("superman's name is:", zhangsan.name)
print("superman is:(0-female, 1-male)", zhangsan.gender)
result = zhangsan.nine_negative_kungfu()
print("If superman is playing negative kungfu, the result is:")
print(result)

lam = lambda x: x + 7
print(lam(3))

# 名称表示对象，圆括号才是执行
# python中万物皆对象

class Foo:
	def __init__(self):
		self.f = 'foo'

print(type(Foo))
print(id(Foo))

