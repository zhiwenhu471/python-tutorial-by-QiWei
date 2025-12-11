def fibs(n):
	result = [0, 1]
	for i in range(n - 2):  # 已经有两个元素了，所以循环 n-2 次
		result.append(result[-2] + result[-1])
	# 	result[-2] 是倒数第二个元素
	return result

lst = fibs(10)
print(lst)