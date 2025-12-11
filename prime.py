"""
素数收集
"""
import math

def is_prime(n): # 素数判断函数
	if n <= 1:
		return False
	for i in range(2, int(math.sqrt(n)) + 1):
		if n % i == 0:
			return False
	return True

def choice_prime(*args): # *args means variable number of arguments
	primes = [i for i in args if is_prime(i)]
	return primes

p = choice_prime(1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15)
print(p)

