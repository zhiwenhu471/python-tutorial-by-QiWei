class Student:
	def __init__(self, name, age, gender):
		self._name = name # 受保护的只能本类和子类访问
		self.__age = age # 私有的，只能类本身访问
		self.gender = gender # 普通的实例属性，类的内部、外部及子类都可以访问

	def _fun1(self): # 受保护的 
		print('子类及本身可以访问')

	def __fun2(self): # 私有的
		print('只有定义的类可以访问')

	def show(self): # 普通的实例方法
		self._fun1() # 类本身访问受保护的方法
		self.__fun2() # 类本身访问私有方法
		print(self._name) # 受保护的实例属性
		print(self.__age) # 私有的实例属性

stu = Student("John", 23, "male")
print(stu._name)
# print(stu.__age) 报错
print(stu._Student__age) # 可以访问

stu._fun1()
# stu.__fun2() 报错
stu._Student__fun2() # 可以访问

print(dir(stu))
print()

