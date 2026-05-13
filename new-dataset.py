import networkx as nx
import random
import os

# =====================================================
# 1️⃣ Load Main Graph
# =====================================================
main_graph_file = "/home/hp/Desktop/reinforcement-learning/wiki-Vote.txt/Wiki-Vote.txt"
G_main = nx.read_edgelist(main_graph_file, nodetype=int)

nodes = list(G_main.nodes())
n_nodes = len(nodes)

random.shuffle(nodes)

# =====================================================
# 2️⃣ Assign 2 Communities (80:20)
# =============================================email
minority_ratio = 0.2
n_minority = int(n_nodes * minority_ratio)

main_communities = {}
for i, node in enumerate(nodes):
    main_communities[node] = 0 if i < n_minority else 1  # 0=minority, 1=majority

print("Main graph communities assigned")
print("Minority:", sum(v == 0 for v in main_communities.values()))
print("Majority:", sum(v == 1 for v in main_communities.values()))

# Save main graph communities
os.makedirs("main_graph", exist_ok=True)
with open("main_graph/main_graph_communities.txt", "w") as f:
    for n, c in main_communities.items():
        f.write(f"{n} {c}\n")

# =====================================================
# 3️⃣ Assign Budget & Cost to Main Graph
# =====================================================
node_budget = {n: random.randint(800, 1000) for n in nodes}
node_cost = {n: random.randint(50, 100) for n in nodes}

with open("main_graph/main_graph_budget.txt", "w") as f:
    for n, b in node_budget.items():
        f.write(f"{n} {b}\n")

with open("main_graph/main_graph_cost.txt", "w") as f:
    for n, c in node_cost.items():
        f.write(f"{n} {c}\n")

print("Budgets & costs assigned to main graph")

# =====================================================
# 4️⃣ Sample Subgraphs (inherit everything)
# =====================================================
subgraph_folder = "subgraphs"
os.makedirs(subgraph_folder, exist_ok=True)

n_subgraphs = 20
subgraph_size = 1000

for i in range(1, n_subgraphs + 1):

    sub_nodes = set(random.sample(nodes, subgraph_size))
    sub_G = G_main.subgraph(sub_nodes).copy()

    sub_comm = {n: main_communities[n] for n in sub_nodes}
    sub_budget = {n: node_budget[n] for n in sub_nodes}
    sub_cost = {n: node_cost[n] for n in sub_nodes}

    # Save subgraph
    nx.write_graphml(
        sub_G,
        os.path.join(subgraph_folder, f"hab10k_{i}.graphml")
    )


    # Save communities
    with open(os.path.join(subgraph_folder, f"hab10k_{i}_communities.txt"), "w") as f:
        for n, c in sub_comm.items():
            f.write(f"{n} {c}\n")

    # Save budget
    with open(os.path.join(subgraph_folder, f"hab10k_{i}_budget.txt"), "w") as f:
        for n, b in sub_budget.items():
            f.write(f"{n} {b}\n")

    # Save cost
    with open(os.path.join(subgraph_folder, f"hab10k_{i}_cost.txt"), "w") as f:
        for n, c in sub_cost.items():
            f.write(f"{n} {c}\n")

    print(f"Saved subgraph {i}/{n_subgraphs}")

# =====================================================
# 5️⃣ Split Communities WITH Budget & Cost
# =====================================================
print(">>> ENTERING STEP 5 <<<")

for i in range(1, n_subgraphs + 1):
    print(f"Processing hab10k_{i}")

    comm_file = os.path.join(subgraph_folder, f"hab10k_{i}_communities.txt")
    budget_file = os.path.join(subgraph_folder, f"hab10k_{i}_budget.txt")
    cost_file = os.path.join(subgraph_folder, f"hab10k_{i}_cost.txt")

    if not (os.path.exists(comm_file) and os.path.exists(budget_file) and os.path.exists(cost_file)):
        print("Missing files for hab10k_", i)
        continue

    # Load mappings
    community = {}
    budget = {}
    cost = {}

    with open(comm_file) as f:
        for line in f:
            n, c = map(int, line.split())
            community[n] = c

    with open(budget_file) as f:
        for line in f:
            n, b = map(int, line.split())
            budget[n] = b

    with open(cost_file) as f:
        for line in f:
            n, c = map(int, line.split())
            cost[n] = c

    # Separate nodes
    minority_nodes = [n for n in community if community[n] == 0]
    majority_nodes = [n for n in community if community[n] == 1]

    base_folder = os.path.join(subgraph_folder, f"hab10k_{i}_by_community")
    os.makedirs(base_folder, exist_ok=True)

    for label, nodes_list in [("minority", minority_nodes), ("majority", majority_nodes)]:
        comm_folder = os.path.join(base_folder, label)
        os.makedirs(comm_folder, exist_ok=True)

        with open(os.path.join(comm_folder, "nodes.txt"), "w") as f:
            for n in nodes_list:
                f.write(f"{n}\n")

        with open(os.path.join(comm_folder, "budget.txt"), "w") as f:
            for n in nodes_list:
                f.write(f"{budget[n]}\n")

        with open(os.path.join(comm_folder, "cost.txt"), "w") as f:
            for n in nodes_list:
                f.write(f"{cost[n]}\n")

    print(f"Saved communities with budget & cost for hab10k")
