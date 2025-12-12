import sys

def parse_data(filename: str):
	out = []
	with open(filename, 'r') as file:
		for line in file:
			raw_adjacency_line = line.split(']')
			indicator_light_diagram = [c == "#" for c in raw_adjacency_line[0].strip()[1:]]
			left = raw_adjacency_line[1]
			split_left = left.strip().split("{")
			buttons = [[int(b) for b in e[1:-1].split(',')] for e in split_left[0].strip().split(" ")]
			joltages = [int(e) for e in split_left[1].strip()[:-1].split(',')]

			out.append({
				"buttons": buttons,
				"indicator_light_diagram": indicator_light_diagram,
				"joltages": joltages
			})

	return out

def apply_button(state, button):
	new_state = [e for e in state]
	for i in button:
		new_state[i] = not new_state[i]
	return new_state

def state_to_int(state):
	out = 0
	for i in range(len(state)):
		if state[i]:
			out += 2 ** i
	return out

def solve_entry(entry):
	seen = {0}
	queue = [([False for _ in entry["indicator_light_diagram"]], 0)]

	while queue:
		(current_state, nb_clicks) = queue.pop(0)

		if current_state == entry["indicator_light_diagram"]:
			return nb_clicks

		for button in entry["buttons"]:
			new_state = apply_button(current_state, button)
			hashable_new_state = state_to_int(new_state)
			if hashable_new_state not in seen:
				queue.append((new_state, nb_clicks + 1))
				seen.add(hashable_new_state)


def solve_all(entries):
	partial_results = [solve_entry(entry) for entry in entries]
	return sum(partial_results)

def solve(filename):
	data = parse_data(filename)
	out = solve_all(data)
	return out

if __name__ == '__main__':
	if len(sys.argv) == 1:
		filename = input("Which file do you want to solve?\n>")
	else:
		filename = sys.argv[1]

	print(f"Solving <{filename}>:")
	sol = solve(filename)
	print(sol, len(str(sol)))
