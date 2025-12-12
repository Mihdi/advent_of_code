import sys

def verbose(s):
	VERBOSE = False
	if VERBOSE:
		print(s)

def convert_line_to_rotation(line: str):
	sign = -1 if line[0] == "L" else 1
	data = int(line[1:])
	rot = sign * data

	return rot, sign, data

def solve(filename):
	current_pos = 50
	zero_counts = 0

	with open(filename, 'r') as file:
		for line in file:
			rot, sign, data = convert_line_to_rotation(line)
			verbose(rot)
			while data > 0:
				data -= 1
				current_pos += sign
				current_pos %= 100
				if current_pos == -1:
					current_pos = 99
				zero_counts += current_pos == 0
				verbose(f"\tcurrent_pos: {current_pos}\tzero_counts: {zero_counts}")


	return zero_counts


if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	print(solve(filename))