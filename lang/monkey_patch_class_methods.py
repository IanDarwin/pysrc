#!/usr/bin/env python

# Monkey patching lets you add/remove methods in a class
# on the fly; class methods take effect immediately
# even on existing methods of the class.

class A:
    count: int
    min: int = 0;
    instantiations: ClassVar[int] = 0

a = A()
try:
	print(a.count)
except AttributeError as ae:
	print("As expected,", ae);
a.count = 0
a.blather = "Oh, yeah!"
print("An ugly version of 'a':", a)

def newconstr(self):
	self.count = 0;
	A.instantiations += 1
A.__init__ = newconstr
a = A()
print("a.count is now", a.count)
0
a.count = 1
print("a.count is now", a.count)

def newstr(self):
    return f'A(count={self.count} of {A.instantiations} instantiation)'
A.__str__ = newstr

# This will print using the new __str__
print("A nicer version of 'a':", a)
