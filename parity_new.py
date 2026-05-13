import networkx as nx
import random
import numpy as np
import os
from collections import deque
import torch
import torch.nn as nn
import torch.optim as optim
from collections import defaultdict
import pandas as pd
import time

def save_results_to_excel(
    file_path,
    budget,
    avg_profit_earned,
    max_profit_earned,
    seed_set,
    seed_set_size,
    seed_set_cost,
    remaining_budget,
    outreach,
    fairness,
    execution_time,
    rl
):
    """
    Saves experiment results to an Excel file (LibreOffice compatible).
    Appends new rows automatically.
    """

    # Prepare row data
    data = {
        "Budget": budget,
        "AVg Profit Earned": avg_profit_earned,
        "Max Profit Earned": max_profit_earned,
        "Seed Set": str(seed_set),
        "Seed Set Size": seed_set_size,
        "Seed Set Cost": seed_set_cost,
        "Remaining Budget": remaining_budget,
        "Outreach": outreach,
        "Fairness": fairness,
        "Execution Time": execution_time,
        "RL": rl
    }

    df_new = pd.DataFrame([data])

    # If file exists, append; otherwise create
    if os.path.exists(file_path):
        df_existing = pd.read_excel(file_path)
        df_final = pd.concat([df_existing, df_new], ignore_index=True)
    else:
        df_final = df_new

    # Save to Excel
    df_final.to_excel(file_path, index=False)

    print("Results saved successfully.")


visdict=defaultdict(int)
communitydict=dict()

def parity_seeding_budgeted(G, budget, community_dict, cost_dict):
    """
    Budget-constrained parity seeding using degree centrality.

    Parameters:
        G (networkx.Graph): Input graph
        budget (float or int): Total available budget
        community_dict (dict): {community_id: [nodes]}
        cost_dict (dict): {node: cost}

    Returns:
        list: Selected seed nodes
    """
    # Degree centrality (raw degree is sufficient)
    degree = dict(G.degree())

    total_nodes = sum(len(nodes) for nodes in community_dict.values())

    # Proportional budget allocation per group
    group_budget = {
        comm: budget * (len(nodes) / total_nodes)
        for comm, nodes in community_dict.items()
    }

    # Rank nodes within each group by degree
    ranked_by_group = {
        comm: sorted(nodes, key=lambda v: degree.get(v, 0), reverse=True)
        for comm, nodes in community_dict.items()
    }

    selected = []
    remaining_budget = budget
    group_remaining = group_budget.copy()

    # Round-robin selection to preserve parity
    finished = False
    idx = 0

    while not finished and remaining_budget > 0:
        finished = True

        for comm, nodes in ranked_by_group.items():
            if idx >= len(nodes):
                continue

            v = nodes[idx]
            cost = cost_dict.get(v, float("inf"))

            if cost <= group_remaining[comm] and cost <= remaining_budget:
                selected.append(v)
                group_remaining[comm] -= cost
                remaining_budget -= cost
                finished = False

        idx += 1

    return selected,remaining_budget

def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
    active = set(seed_set)
    queue = deque(seed_set)
    # p=random.choice([0.1,0.01,0.001])
    while queue:
        u = queue.popleft()

        for v in G.neighbors(u) :
            if v not in active and visdict[v]==0:
                if random.random() < p:
                    visdict[v]=1
                    active.add(v)
                    profit+=budgetdict[v]
                    queue.append(v)
    return active,profit

def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
    if dummy_seeds is None:
        dummy_seeds = set()
    
    max_profit=0
    total_profit=0
    total_spread = 0
    total_fairness=0
    full_seed_set = set(seed_set) | set(dummy_seeds)

    for i in range(mc_runs):
        visdict.clear()
        activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
        totnodes=len(G.nodes())
        spread = len(activated - dummy_seeds)   
        total_spread += spread/totnodes

        fairnes=fairness(G,activated,budgetdict)

        total_fairness+=fairnes
        total_profit+=profit
    
    return total_spread / mc_runs,total_fairness / mc_runs,total_profit/mc_runs

def fairness(Graph,seed_set,budgetdict):

    mini=1e7
    influencedseeds,influencedseedsprofit =ic_bfs(Graph,seed_set,budgetdict,p=0.1)
    for community,C_nodes in communitydict.items():

            common_influenced_seeds_len=len(set(C_nodes) & influencedseeds)  
            common_influenced_seeds=(set(C_nodes) & influencedseeds) 

            profit_common=0
            profit_community=0
            C_nodes_len=len(C_nodes)

            if C_nodes_len==0 or common_influenced_seeds_len==0:
                continue 

            for v in common_influenced_seeds:
                    profit_common+=budgetdict[v]

            # print(budgetdict)
            for k,v in budgetdict.items():
                    profit_community+=v 

            sigmai=profit_common/profit_community
            mini=min(mini,sigmai)  
        
    return mini         

def simfairic(f1,seed_set,budgetdict,phi=0.5):
    influencedseeds,influencedseedsprofit = ic_bfs(f1,seed_set,budgetdict, p=0.1)
    sigma=len(influencedseeds)/1000
    return influencedseedsprofit+(phi*fairness(f1,seed_set,budgetdict)),influencedseedsprofit

def avg_outreach_fairness(G,seed_set,m,budgetdict):
    avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
    return avg_outreach,avg_fairness,profit 


def train_dq4fairim(
    t1,
    budget,
    episodes=720,
):  

    maxpro=-1
    totprofit=0
    maxout=-1
    maxfair=-1
    sumout=0
    sumfair=0
    totprofit=0
    budget=budget
    sumpro=0

    for ep in range(episodes):
        communitydict.clear()
        visdict.clear()
 
        totprofit=0

        print(f"\n=== Episode {ep} ===")

        subgraphno = random.choice((1,60))
        base_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{subgraphno}.graphml"
        budget_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{subgraphno}_budget.txt"
        cost_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{subgraphno}_cost.txt"
        majority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{subgraphno}_by_community/majority'
        minority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{subgraphno}_by_community/minority'
        Graph = nx.read_graphml(base_path1)
        Graph = nx.relabel_nodes(Graph, lambda x: int(x))

        def read_node_budget(file_path):

            node_list = []
            budget_dict = {}

            with open(file_path, 'r') as f:
             for line in f:
                    parts = line.strip().split()
                    if len(parts) != 2:
                        continue  # skip malformed lines
                    node, budget = parts
                    node = int(node)
                    budget = float(budget)  # or int(budget) if always integer

                    node_list.append(node)
                    budget_dict[node] = budget

            return   budget_dict

        def read_node_cost(file_path):

            node_list = []
            cost_dict = {}

            with open(file_path, 'r') as f:
             for line in f:
                    parts = line.strip().split()
                    if len(parts) != 2:
                        continue  # skip malformed lines
                    node, cost = parts
                    node = int(node)
                    cost = float(cost)  # or int(budget) if always integer

                    node_list.append(node)
                    cost_dict[node] = cost

            return   cost_dict


        for filename in os.listdir(majority_path):
         file = os.path.join(majority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
            communitydict.update({f'majority {filename}':C_nodes})    

        for filename in os.listdir(minority_path):
         file = os.path.join(minority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
            communitydict.update({f'minority {filename}':C_nodes})    


        budict=read_node_budget(budget_path1)
        costdict=read_node_cost(cost_path1)
   
        totprofit=0
        seeds,rbudget = parity_seeding_budgeted(Graph, budget,communitydict,costdict)
        X=set(seeds)
        

        act,pro=ic_bfs(Graph, X,budict,p=0.1)
        totprofit+=pro

        if totprofit>maxpro:
            resultant_seeds=seeds
            remaining_budget=rbudget
            final_subgraph=subgraphno
            
        print("resultant subgraphno ",final_subgraph)


        outreach,fairness,profit=avg_outreach_fairness(Graph, X, 1000,budict)
        maxpro=max(profit,maxpro)
        sumpro+=totprofit

        sumout+=outreach
        sumfair+=fairness
        maxout=max(outreach,maxout)
        maxfair=max(fairness,maxfair)
        print(f"maximum outreach is: {maxout}")
        print(f"average outreach is: {sumout/(ep+1)}")
        print(f"maximum fairness is: {maxfair}")
        print(f"average fairness is: {sumfair/(ep+1)}")

        print("remaining budget ",remaining_budget)
    cost_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/hab10k/subgraphs/hab10k_{final_subgraph}_cost.txt"
    def read_node_cost(file_path):

        node_list = []
        cost_dict = {}

        with open(file_path, 'r') as f:
            for line in f:
                    parts = line.strip().split()
                    if len(parts) != 2:
                        continue  
                    node, cost = parts
                    node = int(node)
                    cost = float(cost) 

                    node_list.append(node)
                    cost_dict[node] = cost

        return   cost_dict
    
    costdict=read_node_cost(cost_path1)
    t2=time.time()
    resultant_seeds= resultant_seeds
    cost=0
    for i in resultant_seeds:
        cost+=costdict[i]

    print("cost is ",cost)
    save_results_to_excel(
    file_path="/home/hp/Desktop/reinforcement-learning/results-parity.ods",
    budget=budget,
    avg_profit_earned=sumpro/720,
    max_profit_earned=maxpro,
    seed_set=resultant_seeds,
    seed_set_size=len(resultant_seeds),
    seed_set_cost=cost,
    remaining_budget=remaining_budget,
    outreach=maxout,
    fairness=maxfair,
    execution_time=t2-t1,
    rl=episodes
        )


budgets=[500,1000,1500,2000,2500,3000]
for budget in budgets:
    t1=time.time()
    q=train_dq4fairim(t1,budget)

