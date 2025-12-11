class Cat:
	ears = 2
	legs = 4
	def __init__(self, color):
		self.color = color

	@staticmethod # 静态方法装饰器，它可以将一个类的方法，变成静态方法
	def speak():
		print('Meow, Meow')

black_cat = Cat("black")
white_cat = Cat("white")
black_cat.speak()
white_cat.speak()

Cat.speak()

print(Cat.speak)  # <function Cat.speak at 0x000001E2C3B3D4C0>

# 对于静态方法，通过实例/类，都可以调用，而且是同一个对象

print()

class OddEven:
	def __init__(self, numbers):
		self.odds = [i for i in numbers if self.is_odd(i)]
		self.evens = [i for i in numbers if i not in self.odds]

	@staticmethod
	def is_odd(x):
		if x % 2 == 1:
			return True
		return False

n = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]

r = OddEven(n)
print(r.odds)
print(r.evens)
