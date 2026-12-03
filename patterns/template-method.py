class Controller:
	def control(self):
		self.header()
		self.part2()
		self.part3()
		self.footer()
	def header(self):
		print("Header")
	def footer(self):
		print("Footer")
class Impl(Controller):
	def part2(self):
		print("Part 2 of algorithm")
	def part3(self):
		print("Part 3 of algorithm")

if __name__ == "__main__":
	c = Controller()
	c.control()
