# Type-hinted variables have the type after the far name with a colon, like i:int
# They can be used in the function definition:

def fool(x:float) -> str:
	return str(x)

print(fool(123.45))

print(fool(123))
print(type(fool(456)))

# But python does not enforce type checking (as usual for Python), unlike most langs.
# And str(string) just returns the string harmlessly.
print(fool("A string"))
