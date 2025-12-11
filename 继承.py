# python中，一个子类可以继承N个父类
# 一个父类也可以拥有N个子类
# 如果一个类没有继承任何类，那么这个类默认继承的是Object类

class Person:
	def __init__(self, name, age):
		self.name = name
		self.age = age

	def show(self):
		print(f"大家好，我叫:{self.name}, 我今年:{self.age}岁")

# Student继承Person类
class Student(Person):
	def __init__(self, name, age, stuno):
		super().__init__(name, age) # 调用父类的初始化方法
		self.stuno = stuno

# Doctor继承Person类
class Doctor(Person):
	def __init__(self, name, age, apartment):
		super().__init__(name, age)
		self.apartment = apartment

	def show(self):  # 重写父类的方法
		print(f"大家好，我叫:{self.name}, 我今年:{self.age}岁, 我是一个医生， 我工作的科室是:{self.apartment}")

stu = Student("Maryr", 31, '10290')
stu.show()

doctor = Doctor("Naeu", 58, "surgery")
doctor.show()
