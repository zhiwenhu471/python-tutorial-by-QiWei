class Book:
	lang = 'python'

	def __init__(self, author):
		self.author = author

	def get_name(self):
		return self.author

def foo(x):
		return x * 2

python = Book("laoqi")
python_name = python.get_name()

mul_result = foo(2)

import sys
sys.path.append('D:/python/python大学实用教程-齐伟/module_example.py')
print(sys.path)
print()

import module_example
print(dir(module_example))

print(module_example.foo(2))