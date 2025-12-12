import sys
from functools import reduce

def parse_data(filename: str):
	with open(filename, 'r') as file:
		raw_data = [line for line in file]

	operators_line = raw_data[-1]
	numbers_lines = raw_data[:-1]

	return parse_computations_to_be_performed(operators_line, numbers_lines)

def parse_computations_to_be_performed(operators_line, numbers_lines):
	"""
	probably not the most elegant solution but i'm just doing this one for the streak
	the problem doesn't really appeal to me (it's just a parsing problem :c)
	and it's saturday and I wanna do stuff on my weekend
	"""
	max_line_len = max([len(line) for line in numbers_lines] + [len(operators_line)])

	computations_to_be_performed = []
	current_operator = None
	current_operands = []

	for i_char in range(max_line_len):
		# deciding on which operation to perform
		if i_char < len(operators_line):
			current_char = operators_line[i_char]
			if current_char in ["+", "*"]:
				if current_operator is not None:
					# unless it's the first operator, seeing a new operator marks the end of the previous computation
					computations_to_be_performed.append((current_operator, current_operands))
				# reset the parser state
				current_operator = operators_line[i_char]
				current_operands = []

		# collecting operands
		current_word = ""
		for line in numbers_lines:
			if i_char >= len(line):
				continue
			current_char = line[i_char]
			current_word += current_char

		# sometimes the current word is empty. because ofc, parsing isn't boring enough, we gotta add annoyance
		if not current_word.isspace():
			current_operands.append(int(current_word.strip()))

	# ending all lines marks the end of the last computation
	computations_to_be_performed.append((current_operator, current_operands))

	return computations_to_be_performed

def compute(computation):
	(operator, operands) = computation
	if operator == "+":
		return sum(operands)
	else:
		return reduce(lambda a, b: a * b, operands)

def solve(filename):
	computations = parse_data(filename)
	out = sum([compute(c) for c in computations])
	return out


if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
