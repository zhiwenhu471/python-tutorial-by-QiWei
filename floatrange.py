import itertools

def frange(start, end = None, step = 1.0):
	if end is None:
		end = float(start)
		start = 0.0
	assert step  # this means step != 0
	for i in itertools.count():  # .count() means infinite loop, counting up from 0
		next = start + i * step
		if (step > 0.0 and next >=end) or (step < 0.0 and next <= end):
			break  # exit the loop
		yield next  # yield makes this a generator function

f = frange(1.8, 16, 2)
print(list(f))