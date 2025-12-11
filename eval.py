# eval()可以去掉字符串左右的引号，常与input()合用

s = '3.14 + 3'
print(s, type(s))
x = eval(s)
print(x, type(x))

