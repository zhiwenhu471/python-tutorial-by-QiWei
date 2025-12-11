class ToGram(float):
	def __new__(cls, jin = 0.0):  # cls means ToGram, it can be used to create instance
		gram = jin * 500
		return float.__new__(cls, gram)  # create instance of float and return it, cls is the class of the instance

jin = 2
value = ToGram(jin)
print("{0}jin = {1:.2f}g".format(jin, value))