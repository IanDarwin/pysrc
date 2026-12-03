def call(*args: str, **kwargs: str) -> str:
	print(args, kwargs);
	return None

call("one", "two", "three", next="four")

def compare1(a, b, comparator=None):
	print(f"Comparing {a} and {b} comparing with {comparator}")

# This call will work: the comparator w/o the keyword and '=' is OK
compare1('apples', 'oranges', lambda a, b: a < b)

def compare2(a, b, *, comparator=None):
	print(f"Comparing {a} and {b} comparing with {comparator}")

# The same call here will fail: the bare * says don't pass positionals as keywords
try:
	compare2('apples', 'oranges', lambda a, b: a < b)
except:
	print("The compare2 call failed, as expected.")
