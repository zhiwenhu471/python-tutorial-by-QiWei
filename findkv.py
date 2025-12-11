"""
对字典的查询
"""

def findkv(dct, **kwargs):
	"""
	**kwargs: 键值对
	"""
	r = {k:v for k, v in kwargs.items() if dct.get(k) == v}
	# 这是一个字典推导式
	return r

d = {'a':97, 'b':98, 'c':99, 'd':100, 'e':101, 'g':102, 
'h':103, 'i':104}
fr = findkv(d, a = 97, e = 101)
print(fr)

# 属性
def foo():
	return 3.14
print(dir(foo))

