class Demo:

	def fun1(self):
		print("In fun1")

	# Simulate a typo here to show
	# the effect of two funs with same name
	def fun1(self):
		print("In fun2")

d = Demo()
print("Calling fun1...")
d.fun1()
