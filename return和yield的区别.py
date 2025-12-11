def r_return(n):
	print("You took me.")
	while n > 0:
		print("Before return")
		return n
		n -= 1
		print("After return")

rreturn = r_return(3)
print(rreturn)
# return后面的语句没有执行
print()

# 将return改成yield
def y_yield(n):
	print("You took me.")
	while n > 0:
		print("Before yield")
		yield n
		n -= 1
		print("After yield")

yyield = y_yield(3)
print(yyield.__next__())
print(yyield.__next__())
print(yyield.__next__())
# yield可以返回指定对象，让函数暂停，但不是结束，当再次激活时，函数
# 从暂停位置继续执行

print()

print(dir(yyield))
print(yyield.__sizeof__())  # __sizeof__()显示对象占用内存大小