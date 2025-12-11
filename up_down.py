def convert(s):
	lst = [i.upper() if i == i.lower() else i.lower() for i in s]
	"""
	for i in s:
		if i.islower():
			lst.append(i.upper())
		else:
			lst.append(i.lower())
	"""
	return "".join(lst)

s = "Python"
c = convert(s)
print(c)