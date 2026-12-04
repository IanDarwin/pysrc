funcs = []
# Build a list of functions
for i in [1,2,3,4,5]:
	def x():
		return i
	funcs.append(x)

# Now execute one of the functions
n = funcs[2]()
print(n)
	
