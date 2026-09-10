import sys

# Paste your matrix here or read from a file
matrix_str = """
0 2 1 0 0 0 0 0 0 0 0 0
2 2 0 0 0 0 0 0 0 0 0 0
1 0 0 2 0 0 0 0 0 0 1 0
0 0 2 0 1 0 0 0 0 1 0 0
0 0 0 1 0 2 0 0 0 1 0 0
0 0 0 0 2 0 1 0 1 0 0 0
0 0 0 0 0 1 0 2 1 0 0 0
0 0 0 0 0 0 2 2 0 0 0 0
0 0 0 0 0 1 1 0 2 0 0 0
0 0 0 1 1 0 0 0 0 2 0 0
0 0 1 0 0 0 0 0 0 0 2 1
0 0 0 0 0 0 0 0 0 0 1 2
"""


def adjacency_to_dot(matrix_text, node_prefix="V"):
    # Parse rows into integers
    matrix = [
        [int(x) for x in line.split()]
        for line in matrix_text.strip().splitlines()
        if line.strip()
    ]
    n = len(matrix)

    dot_lines = ["graph G {", '    node [shape=circle, fontname="Helvetica"];']

    # Keep track of added undirected edges to prevent double-counting symmetric entries
    processed_edges = set()

    for i in range(n):
        for j in range(i, n):  # Check upper triangle and diagonal only
            weight = matrix[i][j]
            if weight == 0:
                continue

            u = f"{node_prefix}{i+1}"
            v = f"{node_prefix}{j+1}"

            if i == j:
                # Diagonal entry: Self-loop
                # Each '1' in the diagonal usually means 1 loop
                for _ in range(weight):
                    dot_lines.append(f"    {u} -- {u};")
            else:
                # Off-diagonal entry: Undirected edge between i and j
                for _ in range(weight):
                    dot_lines.append(f"    {u} -- {v};")

    dot_lines.append("}")
    return "\n".join(dot_lines)


# Save to output.dot
dot_output = adjacency_to_dot(matrix_str)
with open("dE.dot", "w") as f:
    f.write(dot_output)

print("Saved graph.dot successfully!")