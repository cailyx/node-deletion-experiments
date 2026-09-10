import networkx as nx
import numpy as np
import scipy.stats as stats

def parse_dotbracket_to_stems(dotbracket, min_stem_length=2):
    """
    Parses a dot-bracket string to find continuous helical stems (>= min_stem_length).
    Returns a list of stems, where each stem is a list of base-pair tuples [(i, j), ...].
    """
    stack = []
    base_pairs = {}
    
    for idx, char in enumerate(dotbracket):
        if char == '(':
            stack.append(idx)
        elif char == ')':
            if stack:
                start = stack.pop()
                base_pairs[start] = idx

    sorted_starts = sorted(base_pairs.keys())
    visited = set()
    stems = []

    for start in sorted_starts:
        if start in visited:
            continue
        
        current_stem = []
        curr_i = start
        curr_j = base_pairs[start]
        
        while curr_i in base_pairs and base_pairs[curr_i] == curr_j:
            current_stem.append((curr_i, curr_j))
            visited.add(curr_i)
            curr_i += 1
            curr_j -= 1
            
        if len(current_stem) >= min_stem_length:
            stems.append(current_stem)

    return stems

def build_dual_graph(stems):
    """
    Constructs a NetworkX dual graph G(V, E) where:
    - Vertices (V) are helical stems.
    - Edges (E) represent single-stranded connectors between stems.
    """
    G = nx.Graph()
    num_stems = len(stems)
    
    if num_stems == 0:
        return G

    for i in range(1, num_stems + 1):
        G.add_node(i, stem_pairs=stems[i-1])

    stem_boundaries = []
    for idx, stem in enumerate(stems, start=1):
        i_min = min(p[0] for p in stem)
        i_max = max(p[0] for p in stem)
        j_min = min(p[1] for p in stem)
        j_max = max(p[1] for p in stem)
        stem_boundaries.append({'id': idx, 'i_range': (i_min, i_max), 'j_range': (j_min, j_max)})

    all_strand_segments = []
    for b in stem_boundaries:
        all_strand_segments.append((b['i_range'][0], b['id']))
        all_strand_segments.append((b['i_range'][1], b['id']))
        all_strand_segments.append((b['j_range'][0], b['id']))
        all_strand_segments.append((b['j_range'][1], b['id']))

    all_strand_segments.sort(key=lambda x: x[0])

    for k in range(len(all_strand_segments) - 1):
        node1 = all_strand_segments[k][1]
        node2 = all_strand_segments[k+1][1]
        if node1 != node2:
            G.add_edge(node1, node2)

    return G

def calculate_full_metrics(G):
    """
    Calculates primary Schlick RAG metrics and graph properties.
    """
    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    
    if num_nodes == 0:
        return None

    # 1. Algebraic Connectivity (Lambda_2) - Schlick Framework
    L = nx.laplacian_matrix(G).toarray()
    eigenvalues = np.sort(np.linalg.eigvals(L).real)
    lambda_2 = eigenvalues[1] if len(eigenvalues) > 1 else 0.0

    # 2. Centrality Measures
    cb = nx.betweenness_centrality(G, normalized=True)
    max_cb = max(cb.values()) if cb else 0.0
    
    deg = dict(G.degree())
    max_deg = max(deg.values()) if deg else 0

    # 3. Clustering & Modularity
    avg_clustering = nx.average_clustering(G)

    # 4. Degree Distribution Entropy
    deg_vals = list(deg.values())
    unique, counts = np.unique(deg_vals, return_counts=True)
    probs = counts / len(deg_vals)
    degree_entropy = stats.entropy(probs, base=2)

    return {
        "V (Stems)": num_nodes,
        "E (Edges)": num_edges,
        "Lambda_2 (Rigidity)": lambda_2,
        "Max Betweenness (max C_B)": max_cb,
        "Max Degree (max k_v)": max_deg,
        "Avg Clustering (C_avg)": avg_clustering,
        "Degree Entropy (H)": degree_entropy,
        "Node Betweenness": cb,
        "Node Degrees": deg
    }

# ==========================================
# INPUT YOUR DATA HERE
# ==========================================

human_db = "....((((((((((((.(((((...)))))..))))....)))))))).((((((....))))))....."
yeast_db = "....((.(((((((((......((........)).....))))))))).))(((((.......((........)).......)))))..."

# Run Analysis
human_stems = parse_dotbracket_to_stems(human_db)
yeast_stems = parse_dotbracket_to_stems(yeast_db)

G_human = build_dual_graph(human_stems)
G_yeast = build_dual_graph(yeast_stems)

m_human = calculate_full_metrics(G_human)
m_yeast = calculate_full_metrics(G_yeast)

# ==========================================
# FORMATTED OUTPUT PRINT
# ==========================================

print("=========================================================================")
print("                   DUAL GRAPH METRICS COMPARISON TABLE                   ")
print("=========================================================================")
print(f"{'Metric':<30} | {'Human HIST1H4A (HSL)':<20} | {'Yeast HHF1 (Control)':<20}")
print("-------------------------------------------------------------------------")

keys_to_print = [
    "V (Stems)", "E (Edges)", "Lambda_2 (Rigidity)", 
    "Max Betweenness (max C_B)", "Max Degree (max k_v)", 
    "Avg Clustering (C_avg)", "Degree Entropy (H)"
]

for key in keys_to_print:
    val_h = f"{m_human[key]:.4f}" if isinstance(m_human[key], float) else str(m_human[key])
    val_y = f"{m_yeast[key]:.4f}" if isinstance(m_yeast[key], float) else str(m_yeast[key])
    print(f"{key:<30} | {val_h:<20} | {val_y:<20}")

print("=========================================================================\n")

print("--- DETAILED NODE BREAKDOWN ---")
print("Human HIST1H4A (Node 4 = Metazoan HSL):")
for node in G_human.nodes():
    print(f"  Stem Node {node}: Degree = {m_human['Node Degrees'][node]}, C_B = {m_human['Node Betweenness'][node]:.4f}")

print("\nYeast HHF1 (Ancestral Control):")
for node in G_yeast.nodes():
    print(f"  Stem Node {node}: Degree = {m_yeast['Node Degrees'][node]}, C_B = {m_yeast['Node Betweenness'][node]:.4f}")