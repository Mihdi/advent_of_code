import sys
from tqdm import tqdm
from scipy.optimize import linprog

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

def vector_decomposition_summed(vector, components):
	'''
	 	basically the plan is to do a vector decomposition by using the components as base,
		except there are more components than strictly needed to generate the vector space
		in which the vector exists, 
		and we also need to minimize the coefficients of thedecomposition,
		so we essentially end up with a linear programming problem
	'''
	equations = reorder_components_as_equations(components)
	cost_function = [1 for _ in equations[0]]

	res_report = linprog(
		integrality=3, # means all variables are integers within bounds, or 0
		c=cost_function,
		A_eq=equations,
		b_eq=vector,
	)

	assert res_report["status"] == 0 and res_report["success"]

	return int(res_report['fun'])

def from_button_to_component(button, vec_len):
	out = [0 for _ in range(vec_len)]
	for i in button:
		out[i] = 1
	return out

def reorder_components_as_equations(components):
	out = []
	for i in range(len(components[0])):
		out.append([components[j][i] for j in range(len(components))])
	return out

def solve_entry(entry):
	# omg, this problem threw me back to the good ol' days of linear algebra classes in prépa
	# If you're ever reading this, Mr. Euvrard, thank you for the teachings !!
	components = [from_button_to_component(btn, len(entry["joltages"])) for btn in entry["buttons"]]
	smallest_n_clicks = vector_decomposition_summed(entry["joltages"], components)
	return smallest_n_clicks

def solve_all(entries):
	partial_results = [solve_entry(entry) for entry in tqdm(entries)]
	print(f"partial_results: {partial_results}")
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
