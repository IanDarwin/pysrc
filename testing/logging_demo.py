import logging

logger = logging.getLogger('logging_demo')

def demo(round):
	print("Starting", round)

	logger.warning("I'm warning you! (that this may not work.)")
	try:
		open("no such file")
	except:
		logger.fatal("ERROR: Could not open file")

demo("First round: default log level")

logger.setLevel(logging.ERROR)
print()

demo("Second round: loglevel ERROR")

