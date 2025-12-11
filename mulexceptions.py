while True:
	try:
		a = float(input("first number: "))
		b = float(input("second number: "))
		r = a / b
		print(f"{a} / {b} = {r}")
		break
	except (ZeroDivisionError, ValueError):
		print("try again.")
	except:
		break
		