class Dog:
	pass

dog = Dog()
print(type(dog))
print()

class Student:
	school = 'Central South University'

	def __init__(self, xm, age):
		self.name = xm
		self.age = age

	def show(self):
		print(f"I am {self.name}, I am {self.age}.")

stu1 = Student("Mary", 12)
stu2 = Student("Jack", 15)
stu3 = Student("Bob", 18)
stu4 = Student("Herry", 20)

print(type(stu1))

lst = [stu1, stu2, stu3, stu4]
for item in lst:
	item.show()

# 动态绑定属性和方法
stu1.gender = 'male' # 只有绑定了的stu1有，其他的没有
print(stu1.name, stu1.age, stu1.gender)

def introduce():
	print("我是stu1独有的方法")

stu1.fun = introduce # 函数的一个赋值
stu1.fun() # 调用实例方法，打点调用

