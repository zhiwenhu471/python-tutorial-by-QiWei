class MyRange:
	def __init__(self, n):
		self.i = 1
		self.n = n

	def __iter__(self):
		return self

	def __next__(self):
		if self.i <= self.n:  # 注意这里是 <=, 因为 range(7) 是从 0 到 6 共 7 个数
			i = self.i
			self.i += 1
			return i
		else:
			raise StopIteration()

print("rang(7):", list(range(7)))
print("MyRange(7):", [i for i in MyRange(7)])