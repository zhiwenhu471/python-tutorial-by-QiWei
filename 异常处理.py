# error
# syntax error and exception

for i in range(10):
	print(i)
print()

while True:
	try:
		n = int(input("Please enter integer:"))
		print(n)
		break
	except:
		print("Oo, try again.")

