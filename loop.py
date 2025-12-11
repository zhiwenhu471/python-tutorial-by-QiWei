# 嵌套循环

# 长方形
for i in range(1, 4): # 外层循环行
	for j in range(1, 5): # 内层循环列
		print("*", end = "")
	print() # 空的print()语句，作用是换行,如果没有这句，所有的*都会在一行显示
print("--------------------")

# 正直角三角形
for i in range(1, 5): # 外层循环行
	for j in range(1, i + 1): # 内层循环列
		print("*", end = "")
	print()
print("--------------------")

# 倒三角形
for i in range(1, 5): # 外层循环行
	for j in range(1, 6 - i): # 内层循环列
		print("*", end = "")
	print()
print("--------------------")

# 等腰三角形
for i in range(1, 6):
	for j in range(1, 6 - i):
		print(" ", end = "")
	for k in range(1, i * 2):
		print("*", end = "")
	print()
print("--------------------")