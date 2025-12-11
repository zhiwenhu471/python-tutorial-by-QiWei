def g():
	yield 0
	yield 1
	yield 2

ge = g()
print(ge)
print(type(ge))
print(dir(ge))

print(ge.__next__())
print(ge.__next__())
print(ge.__next__())

