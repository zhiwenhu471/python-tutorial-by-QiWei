# first class example
class Student(object):
	"""docstring for Student"""
	def __init__(self, name, grade, subject):
		self.name = name
		self.grade = grade
		self.subject = subject
	def do_work(self, time):
		if self.grade > 3 and time >2:
			return True
		elif self.grade < 3 and time > 0.5:
			return True
		else:
			return False


def evaluate(result = True):
	if result:
		return 'You are great!'
	else:
		return 'You should work hard!'


class Teacher:
	def __init__(self, name, subject):
		self.name = name
		self.subject = subject


stu_zhang = Student('zhang', 5, 'math')
tea_wang = Teacher('wang', 'math')
teacher_said = evaluate(stu_zhang.do_work(1))
print(f"Teacher {tea_wang.name} said: {stu_zhang.name}, {teacher_said}")

stu_newton = Student('Newton', 6, 'physics')
teacher_newton = evaluate(stu_newton.do_work(4))
print(f"Teacher {tea_wang.name} said: {stu_newton.name}, {teacher_newton}")
print()

# second class example
class Foo:
	lang = 'python'
	def __init__(self, name):
		self.name = name

print(Foo.lang)
print(dir(Foo))
print()

# 类的三大特性，继承，多态，封装

# 单继承
class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age

	def get_name(self):
		return self.name

	def get_age(self):
		return self.age

class Student(Person):
	def __init__(self, school, name, age):
		self.school = school
		# Person.__init__(self, name, age)
		super().__init__(name, age) # 建议使用这种，意思是调用父类的初始化方法，也即是 Person 的 __init__ 方法

	def grade(self, n):
		print(f"{self.name}'s grade is {str(n)}")

stu1 = Student('Central South University', 'Hu zhiwen', 22)
stu1.grade(99)
print(stu1.get_name())
print(stu1.get_age())
print(stu1.school)
print()

# 多继承
class P1:
	p1 = 1

class P2:
	p2 = 2

class C(P1, P2):
	pass

print(dir(C))
print()

class K1:
	def foo(self):
		print('K1-foo')

class K2:
	def foo(self):
		print('K2-foo')

class J1(K1, K2):
	pass

class J2(K1, K2):
	def bar(self):
		print('J2-bar')

class C(J1, J2):
	pass

print(C.__mro__)
"""
在 Python 中，.__mro__ 是一个特殊属性，
全称为 Method Resolution Order（方法解析顺序）。
它定义了多继承场景下，类的方法和属性的查找顺序，
以确保继承关系的确定性和一致性。
"""
m = C()
m.foo()
m.bar()
print()

# 封装和私有化
class Foo:
	__name = 'hu zhiwen' # 前面加双下划线实现私有化, 外部无法访问
	book = 'python'

f = Foo()
print(dir(Foo))
print(f.book)
# print(f.__name) # 报错，无法访问私有属性
print()

class ProtectMe:
	def __init__(self):
		self.me = 'one'
		self.__name = 'two'

	def __python(self): # 私有方法
		print('I love python.')

	def code(self):
		print('which language do you like?')
		self.__python() # 只能在内部使用

p = ProtectMe()
p.code()
print(p.me)
# print(p.__name)
# p.__python() # 外部不能调用
print()

class book:
	def __init__(self, book_name = 'python'):
		self.__book_name = book_name

	def get_name(self):
		print('getting book\'s name.')
		return self.__book_name

	def set_name(self, name):
		print('setting book name.')
		self.__book_name = name
		
	name = property(get_name)

b = book()
print(b.name)

c= book('java')
print(c._book__book_name) # 通过 _类名__属性名 访问私有属性

