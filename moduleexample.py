class Book:
	lang = 'python'

	def __init__(self, author):
		self.author = author

	def get_name(self):
		return self.author

def foo(x):
		return x * 2

python = Book("zhiwen hu")
python_name = python.get_name()

mul_result = foo(2)

import sys
print(sys.path)
