import sys
from colorama import Fore, Back, Style

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			out.append([c for c in line if c != "\n"])
	return out

def print_lines(lines):
	END = "\t"
	assert all([len(lines[i]) == len(lines[0]) for i in range(len(lines))])
	for i in range(len(lines[0])):
		print(i, end="\t")
	print("")
	for line in lines:
		for i in range(len(line)):
			c = line[i]
			if c == "|":
				print(Fore.GREEN + "|", end=END)
			elif c == "^":
				print(Fore.RED + "^", end=END)
			elif c == ".":
				color = Fore.YELLOW
				if all([line[j] != "|" for j in range(0, i)]):
					color = Fore.BLUE
				if all([line[j] != "|" for j in range(i + 1, len(line))]):
					color = Fore.BLUE
				print(color + ".", end=END)
			else:
				print(c, end=END)
			print(Style.RESET_ALL, end="")
		print("")


def print_lines2(lines):
	for line in lines:
		print(f"[{len(line)}] - {line}")

def check_sample(lines):
	i = 0
	with open("expected_from_sample.txt") as file:
		for line in file:
			processed_line = [c for c in line if c != "\n"]
			for j in range(len(processed_line)):
				assert processed_line[j] == lines[i][j], f"i: {i}\tj:{j}\tx: {processed_line[j]}\tf: {lines[i][j]}"
			i += 1 


def foo(lines):
	for i_line in range(len(lines) -1):
		prev_line = lines[i_line]
		curr_line = lines[i_line + 1]

		for i_char in range(len(curr_line)):
			if (prev_line[i_char] in ["S"] or isinstance(prev_line[i_char], int)) and curr_line[i_char] == ".":
				curr_line[i_char] = prev_line[i_char] if isinstance(prev_line[i_char], int) else 1

		for i_char in range(len(curr_line)):
			if (prev_line[i_char] in ["S"] or isinstance(prev_line[i_char], int)) and curr_line[i_char] == "^":
				added = 1 if prev_line[i_char] == "S" else prev_line[i_char]
				if 1 <= i_char and curr_line[i_char - 1]:
					if isinstance(curr_line[i_char - 1], int):
						curr_line[i_char - 1] += added
					else:
						curr_line[i_char - 1] = added

				if i_char + 1 < len(curr_line):
					if isinstance(curr_line[i_char + 1], int):
						curr_line[i_char + 1] += added
					else:
						curr_line[i_char + 1] = added

	count = sum([t for t in curr_line if isinstance(t, int)])
	print_lines(lines)
	# check_sample(lines)
	return count

def solve(filename):
	data = parse_data(filename)
	out = foo(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
