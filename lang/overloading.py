from functools import singledispatch
@singledispatch
def fun(arg, verbose=False):
	if verbose:
		print("Let me say this about that...,", end=" ")
	print(arg)

@fun.register(int)
def _(arg, verbose=False):
	if verbose:
		print("Strength in numbers, eh?", end=" ")
	print(arg)

@fun.register(list)
def _(arg, verbose=False):
	if verbose:
		print("Quantity discount, eh?", end=" ")
	print(arg)

fun("Hello", verbose=True)
fun(123, verbose=True)
fun(["Hello", "Goodbye"], verbose=True)
