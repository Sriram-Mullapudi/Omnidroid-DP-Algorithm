from collections import defaultdict

def total_cost_calculator(n, m, dependencies, sprocket_costs):
    graph = defaultdict(list)
    for dep in dependencies:
        graph[dep[1]].append(dep[0])

    calculated_costs = {}

    def compute_cost(part):
        if part in calculated_costs:
            return calculated_costs[part]

        cost = sprocket_costs[part]
        for dep in graph[part]:
            cost += compute_cost(dep)

        calculated_costs[part] = cost
        return cost

    return compute_cost(n - 1)

if __name__ == "__main__":
    import sys

    if len(sys.argv) != 2:
        print("Provide the input file as an argument.")
        sys.exit(1)

    input_file = sys.argv[1]

    try:
        with open(input_file, "r") as file:
            lines = file.readlines()

        n, m = map(int, lines[0].split())
        deps = [tuple(map(int, lines[i].split())) for i in range(1, m + 1)]
        costs = [int(lines[i]) for i in range(m + 1, m + n + 1)]

        result = total_cost_calculator(n, m, deps, costs)

        print(f"The omnidroid with {n} components and {m} dependencies requires {result} sprockets.")

    except FileNotFoundError:
        print(f"Input file '{input_file}' not found.")

    except Exception as error:
        print(f"Error: {error}")
