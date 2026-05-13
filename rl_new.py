# # import networkx as nx
# # import random
# # import numpy as np
# # import os
# # from collections import deque
# # import torch
# # import torch.nn as nn
# # import torch.optim as optim
# # from collections import defaultdict

# # import pandas as pd
# # import time



# # def save_results_to_excel(
# #     file_path,
# #     budget,
# #     avg_profit_earned,
# #     max_profit_earned,
# #     seed_set,
# #     seed_set_size,
# #     seed_set_cost,
# #     remaining_budget,
# #     outreach,
# #     fairness,
# #     execution_time,
# #     rl
# # ):
# #     """
# #     Saves experiment results to an Excel file (LibreOffice compatible).
# #     Appends new rows automatically.
# #     """

# #     # Prepare row data
# #     data = {
# #         "Budget": budget,
# #         "AVg Profit Earned": avg_profit_earned,
# #         "Max Profit Earned": max_profit_earned,
# #         "Seed Set": str(seed_set),
# #         "Seed Set Size": seed_set_size,
# #         "Seed Set Cost": seed_set_cost,
# #         "Remaining Budget": remaining_budget,
# #         "Outreach": outreach,
# #         "Fairness": fairness,
# #         "Execution Time": execution_time,
# #         "RL": rl
# #     }

# #     df_new = pd.DataFrame([data])

# #     # If file exists, append; otherwise create
# #     if os.path.exists(file_path):
# #         df_existing = pd.read_excel(file_path)
# #         df_final = pd.concat([df_existing, df_new], ignore_index=True)
# #     else:
# #         df_final = df_new

# #     # Save to Excel
# #     df_final.to_excel(file_path, index=False)

# #     print("Results saved successfully.")

# # communitydict=dict()
# # visdict=defaultdict(int)

# # def read_pairs(filename):
# #     pairs = set()
# #     with open(filename, 'r') as f:
# #         for line in f:
# #             a, b = map(int, line.split())
# #             pairs.add((a, b))
# #     return pairs

# # class QNetwork(nn.Module):
# #     def __init__(self, state_dim, hidden_dim=128):
# #         super().__init__()
# #         self.net = nn.Sequential(
# #             nn.Linear(state_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, 1)  # Q(s,a)
# #         )

# #     def forward(self, x):
# #         return self.net(x)

# # def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
# #     active = set(seed_set)
# #     queue = deque(seed_set)
# #     v_budget=0

# #     while queue:
# #         u = queue.popleft()
        
# #         for v in G.neighbors(u):
# #             if v not in active and visdict[v]==0:
# #                 if random.random() < p:
# #                     visdict[v]=1
# #                     # for k,V in communitydict.items():
# #                     #     if v in V:
# #                     #         v_comm=k
# #                     #         ind=V.index(v)

# #                     # for k,V in budgetdict.items():
# #                     #     v_comm=v_comm.split()[0]
# #                     #     kk=k.split()[0]
                        
# #                     #     if kk==v_comm:
# #                     v_budget=budgetdict[v]
# #                     active.add(v)
# #                     profit+=v_budget
# #                     queue.append(v)

# #     return active,profit

# # def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
# #     if dummy_seeds is None:
# #         dummy_seeds = set()
    
# #     max_profit=0
# #     total_spread = 0
# #     total_fairness=0
# #     full_seed_set = set(seed_set) | set(dummy_seeds)

# #     for i in range(mc_runs):
# #         activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
# #         totnodes=len(G.nodes())
# #         spread = len(activated - dummy_seeds)   
# #         total_spread += spread/totnodes

# #         fairnes=fairness(G,activated,budgetdict)

# #         total_fairness+=fairnes
# #         max_profit=max(profit,max_profit)
    
# #     return total_spread / mc_runs,total_fairness / mc_runs,max_profit

# # def fairness(Graph,seed_set,budgetdict):

# #     mini=1e7
# #     influencedseeds,influencedseedsprofit =ic_bfs(Graph,seed_set,budgetdict,p=0.01)
# #     for community,C_nodes in communitydict.items():

# #             common_influenced_seeds_len=len(set(C_nodes) & influencedseeds)  
# #             common_influenced_seeds=(set(C_nodes) & influencedseeds) 

# #             profit_common=0
# #             profit_community=0
# #             C_nodes_len=len(C_nodes)

# #             if C_nodes_len==0 or common_influenced_seeds_len==0:
# #                 continue 

# #             for v in common_influenced_seeds:
# #                     profit_common+=budgetdict[v]

# #             for k,v in budgetdict.items():
# #                     profit_community+=v 

# #             sigmai=profit_common/profit_community
# #             mini=min(mini,sigmai)  
        
# #     return mini         

# # def simfairic(f1,seed_set,ubudget,phi=1):
# #     influencedseeds,influencedseedsprofit = ic_bfs(f1,seed_set,ubudget, p=0.1)
# #     sigma=len(influencedseeds)/1000
# #     return influencedseedsprofit+(phi*fairness(f1,seed_set,ubudget)),influencedseedsprofit

# # def avg_outreach_fairness(G,seed_set,m,budgetdict):
# #     avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
# #     return avg_outreach,avg_fairness,profit  

# # def structure2vec(G, dim=64, iters=10):
# #     mu = {v: np.zeros(dim) for v in G.nodes()}

# #     for _ in range(iters):
# #         mu_new = {}
# #         for v in G.nodes():
# #             neighbors = list(G.neighbors(v))
# #             if neighbors:
# #                 neigh_sum = np.sum([mu[u] for u in neighbors], axis=0)
# #             else:
# #                 neigh_sum = np.zeros(dim)  
# #             mu_new[v] = np.tanh(neigh_sum)
# #         mu = mu_new
# #     return mu

# # def greedy_action(Q, G, X,blocked, eps, node_features, device):

# #     candidates = [v for v in G if v not in X and v not in blocked and v in node_features]
# #     if len(candidates) == 0:
# #         return None

# #     if random.random() < eps:
# #         return random.choice(candidates)

# #     with torch.no_grad():
# #         qs = []
# #         for v in candidates:
# #             s = encode_state(G, X, v, node_features).to(device)
# #             qs.append(Q(s))
# #         return candidates[int(torch.argmax(torch.stack(qs)))]

# # def encode_state(G, X, node, node_features):
# #     feat = [1.0 if node in X else 0.0]

# #     val = node_features.get(node, np.zeros(65))
# #     val = np.array(val).flatten()   # ensure it’s 1D
# #     feat.extend(val.tolist())       # extend works with list
# #     return torch.tensor(feat, dtype=torch.float32)


# # def train_dq4fairim(
# #     budget,
# #     episodes=720,
# #     alpha=1e-3,
# #     eps_start=1.0,
# #     memory_size=10000,
# #     phi=1.0,
# #     m=1000,
# #     eps_min=0.05,
# #     eps_decay=0.995,
# #     batch_size=32,
# #     gamma=1,
# #     device="cpu",
# # ):

# #     state_dim = 65  
# #     Q = QNetwork(state_dim).to(device)
# #     optimizer = optim.Adam(Q.parameters(), lr=alpha)
# #     memory = deque(maxlen=memory_size)
    
# #     costdict=dict()
# #     budgetdict=dict()
# #     eps = eps_start
# #     maxpro=0
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     totpro=0


    

# #     for ep in range(episodes):
        
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         visdict.clear()

# #         budget=totb
# #         totprofit=0
# #         mincost=50

# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((1,12))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))

# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget=dict()
# #         ucost=dict()
        
# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j


# #         node_features = structure2vec(Graph)
# #         node2idx = {node: i for i, node in enumerate(Graph.nodes())}
# #         X = set()
# #         R_prev = 0.0

# #         while budget >= mincost:
# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features, device)
# #             if a_t is None:
# #                 break

# #             a_t_budget=ubudget[a_t]
# #             a_t_cost=ucost[a_t]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic(Graph, X_next,ubudget, phi)
# #             r_t = R_t - R_prev
# #             if r_t < 0:
# #                 continue  

# #             R_prev = R_t
# #             totprofit += R_t_profit
# #             terminal = False

# #             if budget <= 0:
# #                 terminal = True
# #             elif a_t is None:
# #                 terminal = True

            

# #             memory.append((Graph, X.copy(), a_t, r_t, X_next.copy(), terminal,
# #                            node_features.copy(), node2idx.copy()))

# #             X = X_next

# #             if count % 5 == 0 and len(memory) >= batch_size:
# #                 batch = random.sample(memory, batch_size)
# #                 loss = 0

# #                 for (G_s, X_s, a_s, r_s, X_next_s, term_s, node_features_s, node2idx_s) in batch:
   
# #                     s = encode_state(G_s, X_s, a_s, node_features_s).to(device)
# #                     qs = Q(s)

# #                     if term_s:
# #                         y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                     else:
# #                         with torch.no_grad():
# #                             nextqs = []
# #                             for V in G_s.nodes():
# #                                 if V not in X_next_s:
# #                                     s_next = encode_state(G_s, X_next_s, V, node_features_s).to(device)
# #                                     nextqs.append(Q(s_next))
# #                             if len(nextqs) == 0:
# #                                 y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                             else:
# #                                 y = r_s + gamma * torch.max(torch.stack(nextqs))

# #                     loss += (y - qs).pow(2)

# #                 loss = loss / batch_size
# #                 optimizer.zero_grad()
# #                 loss.backward()
# #                 optimizer.step()

# #         print("nodes are: ",X)
# #         eps = max(eps * eps_decay, eps_min)
# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)
# #         maxpro=max(maxpro,max(totprofit,profit))
# #         totpro+=totprofit
# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")

# #     return Q



# # def test_dq4fairim(
# #     t1,
# #     budget,
# #     episodes,
# #     Q,
# #     phi=1.0,
# #     m=1000,
# #     device="cpu"
# # ):


# #     blocked=set()
# #     mincost = 50

# #     mincost=50
# #     visdict.clear()
# #     budgetdict=dict()
# #     costdict=dict()
# #     tob=budget


# #     costdict=dict()
# #     budgetdict=dict()

# #     maxpro=-1
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     sumpro=0

    

# #     for ep in range(episodes):
 
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         budget=totb
# #         totprofit=0
# #         mincost=50
# #         visdict.clear()
# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((13,20))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))


# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget={}
# #         ucost={}

# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j
  

# #         node_features = structure2vec(Graph)


# #         X = set()
# #         R_prev = 0.0
# #         eps=0
# #         while budget >= mincost:

# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features, device)
            
# #             if a_t is None:
# #                 break
           
# #             for k,v in communitydict.items():
                    
# #                     if a_t in v:
# #                         a_t_comm=k
# #                         ind=v.index(a_t)

# #             for k,v in costdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_cost=v[ind]

# #             for k,v in budgetdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_budget=v[ind]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic(Graph, X_next,ubudget, phi)
# #             totprofit += R_t_profit
# #             rbudget=budget
    

# #             X = X_next          

# #         if totprofit>maxpro:
# #             resultant_seeds=X
# #             remaining_budget=rbudget
# #             final_subgraph=subgraphno
# #             maxpro=totprofit

# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)


# #         maxpro=max(profit,maxpro)
# #         sumpro+=profit

# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")


# #     cost_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{final_subgraph}_cost.txt"
# #     def read_node_cost(file_path):

# #         node_list = []
# #         cost_dict = {}

# #         with open(file_path, 'r') as f:
# #             for line in f:
# #                     parts = line.strip().split()
# #                     if len(parts) != 2:
# #                         continue  
# #                     node, cost = parts
# #                     node = int(node)
# #                     cost = float(cost) 

# #                     node_list.append(node)
# #                     cost_dict[node] = cost

# #         return   cost_dict
    
# #     costdict=read_node_cost(cost_path1)
# #     print(subgraphno)
# #     t2=time.time()
# #     resultant_seeds= X
# #     cost=0
# #     for i in resultant_seeds:
# #         cost+=ucost[i]

# #     print("cost is ",cost)
# #     save_results_to_excel(
# #     file_path="/home/hp/Desktop/reinforcement-learning/results-profit.ods",
# #     budget=tob,
# #     avg_profit_earned=sumpro/720,
# #     max_profit_earned=maxpro,
# #     seed_set=resultant_seeds,
# #     seed_set_size=len(resultant_seeds),
# #     seed_set_cost=cost,
# #     remaining_budget=remaining_budget,
# #     outreach=maxout,
# #     fairness=maxfair,
# #     execution_time=t2-t1,
# #     rl=episodes
# #         )


# # budgets=[500,1000,1500,2000,2500,3000]
# # for budget in budgets:
# #     q=train_dq4fairim(budget)
# #     t1=time.time()
# #     test_dq4fairim(t1,budget,720,q)


























































































































# # import networkx as nx
# # import random
# # import numpy as np
# # import os
# # from collections import deque
# # import torch
# # import torch.nn as nn
# # import torch.optim as optim
# # from collections import defaultdict

# # import pandas as pd
# # import time

# # bpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_budget.txt"

# # ubudget = {}
# # with open(bpath, 'r') as f:
# #         for line in f:
# #             # Skip empty lines
# #             if not line.strip():
# #                 continue
# #             parts = line.strip().split()
# #             if len(parts) != 2:
# #                 print(f"Skipping malformed line: {line}")
# #                 continue
# #             node, budget = parts
# #             try:
# #                 ubudget[int(node)] = float(budget)
# #             except ValueError:
# #                 print(f"Skipping line with invalid number: {line}")
# #                 continue


# # cpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_cost.txt"

# # ucost = {}
# # with open(cpath, 'r') as f:
# #         for line in f:
# #             # Skip empty lines
# #             if not line.strip():
# #                 continue
# #             parts = line.strip().split()
# #             if len(parts) != 2:
# #                 print(f"Skipping malformed line: {line}")
# #                 continue
# #             node, cost = parts
# #             try:
# #                 ucost[int(node)] = float(budget)
# #             except ValueError:
# #                 print(f"Skipping line with invalid number: {line}")
# #                 continue


# # def save_results_to_excel(
# #     file_path,
# #     budget,
# #     avg_profit_earned,
# #     max_profit_earned,
# #     seed_set,
# #     seed_set_size,
# #     seed_set_cost,
# #     remaining_budget,
# #     outreach,
# #     fairness,
# #     execution_time,
# #     rl
# # ):
# #     """
# #     Saves experiment results to an Excel file (LibreOffice compatible).
# #     Appends new rows automatically.
# #     """

# #     # Prepare row data
# #     data = {
# #         "Budget": budget,
# #         "AVg Profit Earned": avg_profit_earned,
# #         "Max Profit Earned": max_profit_earned,
# #         "Seed Set": str(seed_set),
# #         "Seed Set Size": seed_set_size,
# #         "Seed Set Cost": seed_set_cost,
# #         "Remaining Budget": remaining_budget,
# #         "Outreach": outreach,
# #         "Fairness": fairness,
# #         "Execution Time": execution_time,
# #         "RL": rl
# #     }

# #     df_new = pd.DataFrame([data])

# #     # If file exists, append; otherwise create
# #     if os.path.exists(file_path):
# #         df_existing = pd.read_excel(file_path)
# #         df_final = pd.concat([df_existing, df_new], ignore_index=True)
# #     else:
# #         df_final = df_new

# #     # Save to Excel
# #     df_final.to_excel(file_path, index=False)

# #     print("Results saved successfully.")


# # communitydict=dict()
# # visdict=defaultdict(int)

# # def read_pairs(filename):
# #     pairs = set()
# #     with open(filename, 'r') as f:
# #         for line in f:
# #             a, b = map(int, line.split())
# #             pairs.add((a, b))
# #     return pairs

# # class QNetwork(nn.Module):
# #     def __init__(self, state_dim, hidden_dim=128):
# #         super().__init__()
# #         self.net = nn.Sequential(
# #             nn.Linear(state_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, 1)  # Q(s,a)
# #         )

# #     def forward(self, x):
# #         return self.net(x)


# # def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
# #     active = set(seed_set)
# #     queue = deque(seed_set)
# #     v_budget=0

# #     while queue:
# #         u = queue.popleft()
        
# #         for v in G.neighbors(u):
# #             if v not in active and visdict[v]==0:
# #                 if random.random() < p:
# #                     visdict[v]=1
# #                     v_budget=budgetdict[v]
# #                     active.add(v)
# #                     profit+=v_budget
# #                     queue.append(v)

# #     return active,profit


# # def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
# #     if dummy_seeds is None:
# #         dummy_seeds = set()
    
# #     total_profit=0
# #     total_spread = 0
# #     total_fairness=0
# #     full_seed_set = set(seed_set) | set(dummy_seeds)

# #     for i in range(mc_runs):
# #         visdict.clear()
# #         activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
# #         totnodes=len(G.nodes())
# #         spread = len(activated - dummy_seeds)   
# #         total_spread += spread/totnodes

# #         fairnes=fairness_from_activated(G,activated,budgetdict)

# #         total_fairness+=fairnes
# #         total_profit+=profit
    
# #     return total_spread / mc_runs,total_fairness / mc_runs,total_profit/mc_runs

# # def fairness_from_activated(Graph, activated, budgetdict):
# #     """
# #     Compute fairness score of activated nodes.
# #     sigma_i = sum(profit of activated nodes in community i) / sum(profit of all nodes in community i)
# #     Return minimum across communities.
# #     """
# #     mini = float("inf")

# #     for _, C_nodes in communitydict.items():
# #         C_nodes_set = set(C_nodes)
# #         common = C_nodes_set & activated

# #         if not common:
# #             continue

# #         profit_common = sum(budgetdict[v] for v in common)
# #         profit_total = sum(budgetdict[v] for v in C_nodes_set)

# #         if profit_total > 0:
# #             sigma_i = profit_common / profit_total
# #             mini = min(mini, sigma_i)

# #     # if no community had any activated nodes, return 0 fairness
# #     return 0.0 if mini == float("inf") else mini
     

# # def simfairic_safe(G, seed_set, reward_dict, phi=1.0, p=0.1):
# #     """
# #     RL-safe computation of reward combining influence and fairness.
# #     Returns:
# #         total_reward, influence_reward
# #     """
# #     # Run IC diffusion once
# #     activated, influence_reward = ic_bfs(G, seed_set, reward_dict, p=p)

# #     # Compute fairness deterministically from activated nodes
# #     fair_score = fairness_from_activated(G, activated, reward_dict)

# #     total_reward = influence_reward + phi * fair_score

# #     return total_reward, influence_reward


# # def avg_outreach_fairness(G,seed_set,m,budgetdict):
# #     avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
# #     return avg_outreach,avg_fairness,profit  



# # def structure2vec(G, ucost, ubudget, dim=64, iters=3):
# #     """
# #     Simple, stable structure-aware node embedding for RL.
# #     Includes degree, cost, and budget signals.
# #     """
# #     mu = {}
# #     for v in G.nodes():
# #         base = np.random.randn(dim - 3)
# #         mu[v] = np.concatenate([
# #             base,
# #             [G.degree(v), ucost[v], ubudget[v]]
# #         ])

# #     for _ in range(iters):
# #         mu_new = {}
# #         for v in G.nodes():
# #             neigh = list(G.neighbors(v))
# #             if neigh:
# #                 neigh_mean = np.mean([mu[u] for u in neigh], axis=0)
# #             else:
# #                 neigh_mean = mu[v]
# #             mu_new[v] = np.tanh(neigh_mean)
# #         mu = mu_new

# #     return mu

# # def greedy_action(
# #     Q, G, X, blocked, eps,
# #     node_features, budget_left, ucost, device
# # ):
# #     # feasible actions only
# #     candidates = [
# #         v for v in G.nodes()
# #         if v not in X and v not in blocked and ucost[v] <= budget_left
# #     ]

# #     if not candidates:
# #         return None

# #     # exploration
# #     if random.random() < eps:
# #         return random.choice(candidates)

# #     # exploitation
# #     with torch.no_grad():
# #         qvals = []
# #         for a in candidates:
# #             s = encode_state(
# #                 G,X, a, node_features, budget_left, ucost
# #             ).to(device)
# #             qvals.append(Q(s).squeeze())

# #         return candidates[int(torch.argmax(torch.stack(qvals)))]

# # def encode_state(G, X, a, node_features, budget_left, costdict):
# #     feat = []

# #     # action-specific features
# #     feat.extend(node_features[a])        # 64-d

# #     # budget-related state
# #     feat.append(costdict[a])             # action cost
# #     feat.append(budget_left)             # remaining budget
# #     feat.append(len(X))                  # seeds selected so far

# #     return torch.tensor(feat, dtype=torch.float32)



# # def train_dq4fairim(
# #     budget,
# #     episodes=720,
# #     alpha=1e-3,
# #     eps_start=1.0,
# #     memory_size=10000,
# #     phi=1.0,
# #     m=1000,
# #     eps_min=0.05,
# #     eps_decay=0.995,
# #     batch_size=32,
# #     gamma=0.9,
# #     device="cpu",
# # ):

# #     state_dim = 67
# #     Q = QNetwork(state_dim).to(device)
# #     optimizer = optim.Adam(Q.parameters(), lr=alpha)
# #     memory = deque(maxlen=memory_size)
    
# #     costdict=dict()
# #     budgetdict=dict()
# #     eps = eps_start
# #     maxpro=0
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     totpro=0


    

# #     for ep in range(episodes):
        
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         visdict.clear()

# #         budget=totb
# #         totprofit=0
# #         mincost=50

# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((1,12))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))

# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         # ubudget=dict()
# #         # ucost=dict()
        
# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   


# #         node_features = structure2vec(Graph,ucost,ubudget)
# #         node2idx = {node: i for i, node in enumerate(Graph.nodes())}
# #         # Reset visdict at the start of the episode
# #         for v in Graph.nodes():
# #             visdict[v] = 0

# #         X = set()         # selected seeds
# #         R_prev = 0.0      # cumulative reward
# #         totprofit = 0     # total profit

# #         while budget >= mincost:
# #     # Select action using epsilon-greedy policy
# #             a_t = greedy_action(Q, Graph, X, blocked, eps, node_features,budget,ucost, device)
# #     #             Q, G, X, blocked, eps,
# #     # node_features, budget_left, ucost, device
# #             if a_t is None:
# #                 break

# #             a_t_cost = ucost[a_t]
# #             a_t_budget = ubudget[a_t]

# #     # Skip nodes that exceed remaining budget
# #             if budget < a_t_cost:
# #                 blocked.add(a_t)
# #                 continue

# #     # Apply action
# #             budget -= a_t_cost
# #             visdict[a_t] = 1

# #     # Update profit (budget gained minus cost)
# #             totprofit += (a_t_budget - a_t_cost)

# #     # Next state
# #             X_next = X | {a_t}

# #     # Compute RL-safe reward: influence + fairness
# #             R_t, R_t_profit = simfairic_safe(Graph, X_next, ubudget, phi)
# #             r_t = R_t - R_prev
# #             R_prev = R_t
# #             totprofit += R_t_profit

# #     # Terminal condition
# #             terminal = budget <= 0 or a_t is None

# #     # Store transition in replay memory
# #             memory.append((
# #         Graph,
# #         X.copy(),
# #         a_t,
# #         r_t,
# #         X_next.copy(),
# #         terminal,
# #         node_features.copy(),
# #         node2idx.copy()
# #             ))

# #     # Move to next state
# #             X = X_next

# #     # DQN update every 5 steps
# #         if count % 2 == 0 and len(memory) >= batch_size:
# #                 batch = random.sample(memory, batch_size)
# #                 loss = 0
# #                 for (G_s, X_s, a_s, r_s, X_next_s, term_s, node_features_s, node2idx_s) in batch:
# #                     s = encode_state(G_s, X_s, a_s, node_features_s,budget,ucost).to(device)
# #                     # , X, a, node_features, budget_left, costdict
# #                     qs = Q(s)

# #                     if term_s:
# #                      y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                     else:
# #                         nextqs = []
# #                         for V in G_s.nodes():
# #                             if V not in X_next_s:
# #                                 s_next = encode_state(G_s, X_next_s, V, node_features_s,budget,ucost).to(device)
# #                                 nextqs.append(Q(s_next))
# #                         y = r_s + gamma*(torch.max(torch.stack(nextqs))) if nextqs else torch.tensor(r_s, dtype=torch.float32, device=device)

# #                     loss += (y - qs).pow(2)

# #                 loss = loss / batch_size
# #                 optimizer.zero_grad()
# #                 loss.backward()
# #                 optimizer.step()

# #         print("nodes are: ",X)
# #         eps = max(eps * eps_decay, eps_min)
# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)
# #         maxpro=max(maxpro,max(totprofit,profit))
# #         totpro+=totprofit
# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print("maxpro is:",maxpro)
# #         print("profit per id id",totprofit)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")

# #     return Q



# # def test_dq4fairim(
# #     t1,
# #     budget,
# #     episodes,
# #     Q,
# #     phi=1.0,
# #     m=1000,
# #     device="cpu"
# # ):


# #     blocked=set()
# #     mincost = 50

# #     mincost=50
# #     visdict.clear()
# #     budgetdict=dict()
# #     costdict=dict()
# #     tob=budget


# #     costdict=dict()
# #     budgetdict=dict()

# #     maxpro=-1
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     sumpro=0

    

# #     for ep in range(episodes):
 
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         budget=totb
# #         totprofit=0
# #         mincost=50
# #         visdict.clear()
# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((13,20))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))


# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget={}
# #         ucost={}

# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j
  

# #         node_features = structure2vec(Graph,ucost,ubudget)


# #         X = set()
# #         R_prev = 0.0
# #         eps=0
# #         while budget >= mincost:

# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features,budget,ucost, device)
            
# #             if a_t is None:
# #                 break
           
# #             for k,v in communitydict.items():
                    
# #                     if a_t in v:
# #                         a_t_comm=k
# #                         ind=v.index(a_t)

# #             for k,v in costdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_cost=v[ind]

# #             for k,v in budgetdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_budget=v[ind]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic_safe(Graph, X_next,ubudget, phi)
# #             totprofit += R_t_profit
# #             rbudget=budget
    

# #             X = X_next          

# #         if totprofit>maxpro:
# #             resultant_seeds=X
# #             remaining_budget=rbudget
# #             final_subgraph=subgraphno
# #             maxpro=totprofit

# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)


# #         maxpro=max(profit,maxpro)
# #         sumpro+=profit

# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")


# #     cost_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{final_subgraph}_cost.txt"
# #     def read_node_cost(file_path):

# #         node_list = []
# #         cost_dict = {}

# #         with open(file_path, 'r') as f:
# #             for line in f:
# #                     parts = line.strip().split()
# #                     if len(parts) != 2:
# #                         continue  
# #                     node, cost = parts
# #                     node = int(node)
# #                     cost = float(cost) 

# #                     node_list.append(node)
# #                     cost_dict[node] = cost

# #         return   cost_dict
    
# #     costdict=read_node_cost(cost_path1)
# #     print(subgraphno)
# #     t2=time.time()
# #     resultant_seeds= X
# #     cost=0
# #     for i in resultant_seeds:
# #         cost+=ucost[i]

# #     print("cost is ",cost)
# #     save_results_to_excel(
# #     file_path="/home/hp/Desktop/reinforcement-learning/results-crosswalk.ods",
# #     budget=tob,
# #     avg_profit_earned=sumpro/episodes,
# #     max_profit_earned=maxpro,
# #     seed_set=resultant_seeds,
# #     seed_set_size=len(resultant_seeds),
# #     seed_set_cost=cost,
# #     remaining_budget=remaining_budget,
# #     outreach=maxout,
# #     fairness=maxfair,
# #     execution_time=t2-t1,
# #     rl=episodes
# #         )


# # budgets=[500,1000,1500,2000,2500,3000]
# # for budget in budgets:
# #     q=train_dq4fairim(budget)
# #     t1=time.time()
# #     test_dq4fairim(t1,budget,720,q)




































































# # import networkx as nx
# # import random
# # import numpy as np
# # import os
# # from collections import deque
# # import torch
# # import torch.nn as nn
# # import torch.optim as optim
# # from collections import defaultdict

# # import pandas as pd
# # import time



# # def save_results_to_excel(
# #     file_path,
# #     budget,
# #     avg_profit_earned,
# #     max_profit_earned,
# #     seed_set,
# #     seed_set_size,
# #     seed_set_cost,
# #     remaining_budget,
# #     outreach,
# #     fairness,
# #     execution_time,
# #     rl
# # ):
# #     """
# #     Saves experiment results to an Excel file (LibreOffice compatible).
# #     Appends new rows automatically.
# #     """

# #     # Prepare row data
# #     data = {
# #         "Budget": budget,
# #         "AVg Profit Earned": avg_profit_earned,
# #         "Max Profit Earned": max_profit_earned,
# #         "Seed Set": str(seed_set),
# #         "Seed Set Size": seed_set_size,
# #         "Seed Set Cost": seed_set_cost,
# #         "Remaining Budget": remaining_budget,
# #         "Outreach": outreach,
# #         "Fairness": fairness,
# #         "Execution Time": execution_time,
# #         "RL": rl
# #     }

# #     df_new = pd.DataFrame([data])

# #     # If file exists, append; otherwise create
# #     if os.path.exists(file_path):
# #         df_existing = pd.read_excel(file_path)
# #         df_final = pd.concat([df_existing, df_new], ignore_index=True)
# #     else:
# #         df_final = df_new

# #     # Save to Excel
# #     df_final.to_excel(file_path, index=False)

# #     print("Results saved successfully.")

# # communitydict=dict()
# # visdict=defaultdict(int)

# # def read_pairs(filename):
# #     pairs = set()
# #     with open(filename, 'r') as f:
# #         for line in f:
# #             a, b = map(int, line.split())
# #             pairs.add((a, b))
# #     return pairs

# # class QNetwork(nn.Module):
# #     def __init__(self, state_dim, hidden_dim=128):
# #         super().__init__()
# #         self.net = nn.Sequential(
# #             nn.Linear(state_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, 1)  # Q(s,a)
# #         )

# #     def forward(self, x):
# #         return self.net(x)

# # def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
# #     active = set(seed_set)
# #     queue = deque(seed_set)
# #     v_budget=0

# #     while queue:
# #         u = queue.popleft()
        
# #         for v in G.neighbors(u):
# #             if v not in active and visdict[v]==0:
# #                 if random.random() < p:
# #                     visdict[v]=1
# #                     # for k,V in communitydict.items():
# #                     #     if v in V:
# #                     #         v_comm=k
# #                     #         ind=V.index(v)

# #                     # for k,V in budgetdict.items():
# #                     #     v_comm=v_comm.split()[0]
# #                     #     kk=k.split()[0]
                        
# #                     #     if kk==v_comm:
# #                     v_budget=budgetdict[v]
# #                     active.add(v)
# #                     profit+=v_budget
# #                     queue.append(v)

# #     return active,profit

# # def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
# #     if dummy_seeds is None:
# #         dummy_seeds = set()
    
# #     max_profit=0
# #     total_spread = 0
# #     total_fairness=0
# #     full_seed_set = set(seed_set) | set(dummy_seeds)

# #     for i in range(mc_runs):
# #         activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
# #         totnodes=len(G.nodes())
# #         spread = len(activated - dummy_seeds)   
# #         total_spread += spread/totnodes

# #         fairnes=fairness(G,activated,budgetdict)

# #         total_fairness+=fairnes
# #         max_profit=max(profit,max_profit)
    
# #     return total_spread / mc_runs,total_fairness / mc_runs,max_profit

# # def fairness(Graph,seed_set,budgetdict):

# #     mini=1e7
# #     influencedseeds,influencedseedsprofit =ic_bfs(Graph,seed_set,budgetdict,p=0.01)
# #     for community,C_nodes in communitydict.items():

# #             common_influenced_seeds_len=len(set(C_nodes) & influencedseeds)  
# #             common_influenced_seeds=(set(C_nodes) & influencedseeds) 

# #             profit_common=0
# #             profit_community=0
# #             C_nodes_len=len(C_nodes)

# #             if C_nodes_len==0 or common_influenced_seeds_len==0:
# #                 continue 

# #             for v in common_influenced_seeds:
# #                     profit_common+=budgetdict[v]

# #             for k,v in budgetdict.items():
# #                     profit_community+=v 

# #             sigmai=profit_common/profit_community
# #             mini=min(mini,sigmai)  
        
# #     return mini         

# # def simfairic(f1,seed_set,ubudget,phi=1):
# #     influencedseeds,influencedseedsprofit = ic_bfs(f1,seed_set,ubudget, p=0.1)
# #     sigma=len(influencedseeds)/1000
# #     return influencedseedsprofit+(phi*fairness(f1,seed_set,ubudget)),influencedseedsprofit

# # def avg_outreach_fairness(G,seed_set,m,budgetdict):
# #     avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
# #     return avg_outreach,avg_fairness,profit  

# # def structure2vec(G, dim=64, iters=10):
# #     mu = {v: np.zeros(dim) for v in G.nodes()}

# #     for _ in range(iters):
# #         mu_new = {}
# #         for v in G.nodes():
# #             neighbors = list(G.neighbors(v))
# #             if neighbors:
# #                 neigh_sum = np.sum([mu[u] for u in neighbors], axis=0)
# #             else:
# #                 neigh_sum = np.zeros(dim)  
# #             mu_new[v] = np.tanh(neigh_sum)
# #         mu = mu_new
# #     return mu

# # def greedy_action(Q, G, X,blocked, eps, node_features, device):

# #     candidates = [v for v in G if v not in X and v not in blocked and v in node_features]
# #     if len(candidates) == 0:
# #         return None

# #     if random.random() < eps:
# #         return random.choice(candidates)

# #     with torch.no_grad():
# #         qs = []
# #         for v in candidates:
# #             s = encode_state(G, X, v, node_features).to(device)
# #             qs.append(Q(s))
# #         return candidates[int(torch.argmax(torch.stack(qs)))]

# # def encode_state(G, X, node, node_features):
# #     feat = [1.0 if node in X else 0.0]

# #     val = node_features.get(node, np.zeros(65))
# #     val = np.array(val).flatten()   # ensure it’s 1D
# #     feat.extend(val.tolist())       # extend works with list
# #     return torch.tensor(feat, dtype=torch.float32)


# # def train_dq4fairim(
# #     budget,
# #     episodes=720,
# #     alpha=1e-3,
# #     eps_start=1.0,
# #     memory_size=10000,
# #     phi=1.0,
# #     m=1000,
# #     eps_min=0.05,
# #     eps_decay=0.995,
# #     batch_size=32,
# #     gamma=1,
# #     device="cpu",
# # ):

# #     state_dim = 65  
# #     Q = QNetwork(state_dim).to(device)
# #     optimizer = optim.Adam(Q.parameters(), lr=alpha)
# #     memory = deque(maxlen=memory_size)
    
# #     costdict=dict()
# #     budgetdict=dict()
# #     eps = eps_start
# #     maxpro=0
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     totpro=0


    

# #     for ep in range(episodes):
        
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         visdict.clear()

# #         budget=totb
# #         totprofit=0
# #         mincost=50

# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((1,12))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))

# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget=dict()
# #         ucost=dict()
        
# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j


# #         node_features = structure2vec(Graph)
# #         node2idx = {node: i for i, node in enumerate(Graph.nodes())}
# #         X = set()
# #         R_prev = 0.0

# #         while budget >= mincost:
# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features, device)
# #             if a_t is None:
# #                 break

# #             a_t_budget=ubudget[a_t]
# #             a_t_cost=ucost[a_t]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic(Graph, X_next,ubudget, phi)
# #             r_t = R_t - R_prev
# #             if r_t < 0:
# #                 continue  

# #             R_prev = R_t
# #             totprofit += R_t_profit
# #             terminal = False

# #             if budget <= 0:
# #                 terminal = True
# #             elif a_t is None:
# #                 terminal = True

            

# #             memory.append((Graph, X.copy(), a_t, r_t, X_next.copy(), terminal,
# #                            node_features.copy(), node2idx.copy()))

# #             X = X_next

# #             if count % 5 == 0 and len(memory) >= batch_size:
# #                 batch = random.sample(memory, batch_size)
# #                 loss = 0

# #                 for (G_s, X_s, a_s, r_s, X_next_s, term_s, node_features_s, node2idx_s) in batch:
   
# #                     s = encode_state(G_s, X_s, a_s, node_features_s).to(device)
# #                     qs = Q(s)

# #                     if term_s:
# #                         y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                     else:
# #                         with torch.no_grad():
# #                             nextqs = []
# #                             for V in G_s.nodes():
# #                                 if V not in X_next_s:
# #                                     s_next = encode_state(G_s, X_next_s, V, node_features_s).to(device)
# #                                     nextqs.append(Q(s_next))
# #                             if len(nextqs) == 0:
# #                                 y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                             else:
# #                                 y = r_s + gamma * torch.max(torch.stack(nextqs))

# #                     loss += (y - qs).pow(2)

# #                 loss = loss / batch_size
# #                 optimizer.zero_grad()
# #                 loss.backward()
# #                 optimizer.step()

# #         print("nodes are: ",X)
# #         eps = max(eps * eps_decay, eps_min)
# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)
# #         maxpro=max(maxpro,max(totprofit,profit))
# #         totpro+=totprofit
# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")

# #     return Q



# # def test_dq4fairim(
# #     t1,
# #     budget,
# #     episodes,
# #     Q,
# #     phi=1.0,
# #     m=1000,
# #     device="cpu"
# # ):


# #     blocked=set()
# #     mincost = 50

# #     mincost=50
# #     visdict.clear()
# #     budgetdict=dict()
# #     costdict=dict()
# #     tob=budget


# #     costdict=dict()
# #     budgetdict=dict()

# #     maxpro=-1
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     sumpro=0

    

# #     for ep in range(episodes):
 
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         budget=totb
# #         totprofit=0
# #         mincost=50
# #         visdict.clear()
# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((13,20))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))


# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget={}
# #         ucost={}

# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j
  

# #         node_features = structure2vec(Graph)


# #         X = set()
# #         R_prev = 0.0
# #         eps=0
# #         while budget >= mincost:

# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features, device)
            
# #             if a_t is None:
# #                 break
           
# #             for k,v in communitydict.items():
                    
# #                     if a_t in v:
# #                         a_t_comm=k
# #                         ind=v.index(a_t)

# #             for k,v in costdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_cost=v[ind]

# #             for k,v in budgetdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_budget=v[ind]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic(Graph, X_next,ubudget, phi)
# #             totprofit += R_t_profit
# #             rbudget=budget
    

# #             X = X_next          

# #         if totprofit>maxpro:
# #             resultant_seeds=X
# #             remaining_budget=rbudget
# #             final_subgraph=subgraphno
# #             maxpro=totprofit

# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)


# #         maxpro=max(profit,maxpro)
# #         sumpro+=profit

# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")


# #     cost_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{final_subgraph}_cost.txt"
# #     def read_node_cost(file_path):

# #         node_list = []
# #         cost_dict = {}

# #         with open(file_path, 'r') as f:
# #             for line in f:
# #                     parts = line.strip().split()
# #                     if len(parts) != 2:
# #                         continue  
# #                     node, cost = parts
# #                     node = int(node)
# #                     cost = float(cost) 

# #                     node_list.append(node)
# #                     cost_dict[node] = cost

# #         return   cost_dict
    
# #     costdict=read_node_cost(cost_path1)
# #     print(subgraphno)
# #     t2=time.time()
# #     resultant_seeds= X
# #     cost=0
# #     for i in resultant_seeds:
# #         cost+=ucost[i]

# #     print("cost is ",cost)
# #     save_results_to_excel(
# #     file_path="/home/hp/Desktop/reinforcement-learning/results-profit.ods",
# #     budget=tob,
# #     avg_profit_earned=sumpro/720,
# #     max_profit_earned=maxpro,
# #     seed_set=resultant_seeds,
# #     seed_set_size=len(resultant_seeds),
# #     seed_set_cost=cost,
# #     remaining_budget=remaining_budget,
# #     outreach=maxout,
# #     fairness=maxfair,
# #     execution_time=t2-t1,
# #     rl=episodes
# #         )


# # budgets=[500,1000,1500,2000,2500,3000]
# # for budget in budgets:
# #     q=train_dq4fairim(budget)
# #     t1=time.time()
# #     test_dq4fairim(t1,budget,720,q)





# # import networkx as nx
# # import random
# # import numpy as np
# # import os
# # from collections import deque
# # import torch
# # import torch.nn as nn
# # import torch.optim as optim
# # from collections import defaultdict

# # import pandas as pd
# # import time

# # bpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_budget.txt"

# # ubudget = {}
# # with open(bpath, 'r') as f:
# #         for line in f:
# #             # Skip empty lines
# #             if not line.strip():
# #                 continue
# #             parts = line.strip().split()
# #             if len(parts) != 2:
# #                 print(f"Skipping malformed line: {line}")
# #                 continue
# #             node, budget = parts
# #             try:
# #                 ubudget[int(node)] = float(budget)
# #             except ValueError:
# #                 print(f"Skipping line with invalid number: {line}")
# #                 continue


# # cpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_cost.txt"

# # ucost = {}
# # with open(cpath, 'r') as f:
# #         for line in f:
# #             # Skip empty lines
# #             if not line.strip():
# #                 continue
# #             parts = line.strip().split()
# #             if len(parts) != 2:
# #                 print(f"Skipping malformed line: {line}")
# #                 continue
# #             node, cost = parts
# #             try:
# #                 ucost[int(node)] = float(budget)
# #             except ValueError:
# #                 print(f"Skipping line with invalid number: {line}")
# #                 continue


# # def save_results_to_excel(
# #     file_path,
# #     budget,
# #     avg_profit_earned,
# #     max_profit_earned,
# #     seed_set,
# #     seed_set_size,
# #     seed_set_cost,
# #     remaining_budget,
# #     outreach,
# #     fairness,
# #     execution_time,
# #     rl
# # ):
# #     """
# #     Saves experiment results to an Excel file (LibreOffice compatible).
# #     Appends new rows automatically.
# #     """

# #     # Prepare row data
# #     data = {
# #         "Budget": budget,
# #         "AVg Profit Earned": avg_profit_earned,
# #         "Max Profit Earned": max_profit_earned,
# #         "Seed Set": str(seed_set),
# #         "Seed Set Size": seed_set_size,
# #         "Seed Set Cost": seed_set_cost,
# #         "Remaining Budget": remaining_budget,
# #         "Outreach": outreach,
# #         "Fairness": fairness,
# #         "Execution Time": execution_time,
# #         "RL": rl
# #     }

# #     df_new = pd.DataFrame([data])

# #     # If file exists, append; otherwise create
# #     if os.path.exists(file_path):
# #         df_existing = pd.read_excel(file_path)
# #         df_final = pd.concat([df_existing, df_new], ignore_index=True)
# #     else:
# #         df_final = df_new

# #     # Save to Excel
# #     df_final.to_excel(file_path, index=False)

# #     print("Results saved successfully.")


# # communitydict=dict()
# # visdict=defaultdict(int)

# # def read_pairs(filename):
# #     pairs = set()
# #     with open(filename, 'r') as f:
# #         for line in f:
# #             a, b = map(int, line.split())
# #             pairs.add((a, b))
# #     return pairs

# # class QNetwork(nn.Module):
# #     def __init__(self, state_dim, hidden_dim=128):
# #         super().__init__()
# #         self.net = nn.Sequential(
# #             nn.Linear(state_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, hidden_dim),
# #             nn.ReLU(),
# #             nn.Linear(hidden_dim, 1)  # Q(s,a)
# #         )

# #     def forward(self, x):
# #         return self.net(x)


# # def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
# #     active = set(seed_set)
# #     queue = deque(seed_set)
# #     v_budget=0

# #     while queue:
# #         u = queue.popleft()
        
# #         for v in G.neighbors(u):
# #             if v not in active and visdict[v]==0:
# #                 if random.random() < p:
# #                     visdict[v]=1
# #                     v_budget=budgetdict[v]
# #                     active.add(v)
# #                     profit+=v_budget
# #                     queue.append(v)

# #     return active,profit


# # def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
# #     if dummy_seeds is None:
# #         dummy_seeds = set()
    
# #     total_profit=0
# #     total_spread = 0
# #     total_fairness=0
# #     full_seed_set = set(seed_set) | set(dummy_seeds)

# #     for i in range(mc_runs):
# #         visdict.clear()
# #         activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
# #         totnodes=len(G.nodes())
# #         spread = len(activated - dummy_seeds)   
# #         total_spread += spread/totnodes

# #         fairnes=fairness_from_activated(G,activated,budgetdict)

# #         total_fairness+=fairnes
# #         total_profit+=profit
    
# #     return total_spread / mc_runs,total_fairness / mc_runs,total_profit/mc_runs

# # def fairness_from_activated(Graph, activated, budgetdict):
# #     """
# #     Compute fairness score of activated nodes.
# #     sigma_i = sum(profit of activated nodes in community i) / sum(profit of all nodes in community i)
# #     Return minimum across communities.
# #     """
# #     mini = float("inf")

# #     for _, C_nodes in communitydict.items():
# #         C_nodes_set = set(C_nodes)
# #         common = C_nodes_set & activated

# #         if not common:
# #             continue

# #         profit_common = sum(budgetdict[v] for v in common)
# #         profit_total = sum(budgetdict[v] for v in C_nodes_set)

# #         if profit_total > 0:
# #             sigma_i = profit_common / profit_total
# #             mini = min(mini, sigma_i)

# #     # if no community had any activated nodes, return 0 fairness
# #     return 0.0 if mini == float("inf") else mini
     

# # def simfairic_safe(G, seed_set, reward_dict, phi=1.0, p=0.1):
# #     """
# #     RL-safe computation of reward combining influence and fairness.
# #     Returns:
# #         total_reward, influence_reward
# #     """
# #     # Run IC diffusion once
# #     activated, influence_reward = ic_bfs(G, seed_set, reward_dict, p=p)

# #     # Compute fairness deterministically from activated nodes
# #     fair_score = fairness_from_activated(G, activated, reward_dict)

# #     total_reward = influence_reward + phi * fair_score

# #     return total_reward, influence_reward


# # def avg_outreach_fairness(G,seed_set,m,budgetdict):
# #     avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
# #     return avg_outreach,avg_fairness,profit  



# # def structure2vec(G, ucost, ubudget, dim=64, iters=3):
# #     """
# #     Simple, stable structure-aware node embedding for RL.
# #     Includes degree, cost, and budget signals.
# #     """
# #     mu = {}
# #     for v in G.nodes():
# #         base = np.random.randn(dim - 3)
# #         mu[v] = np.concatenate([
# #             base,
# #             [G.degree(v), ucost[v], ubudget[v]]
# #         ])

# #     for _ in range(iters):
# #         mu_new = {}
# #         for v in G.nodes():
# #             neigh = list(G.neighbors(v))
# #             if neigh:
# #                 neigh_mean = np.mean([mu[u] for u in neigh], axis=0)
# #             else:
# #                 neigh_mean = mu[v]
# #             mu_new[v] = np.tanh(neigh_mean)
# #         mu = mu_new

# #     return mu

# # def greedy_action(
# #     Q, G, X, blocked, eps,
# #     node_features, budget_left, ucost, device
# # ):
# #     # feasible actions only
# #     candidates = [
# #         v for v in G.nodes()
# #         if v not in X and v not in blocked and ucost[v] <= budget_left
# #     ]

# #     if not candidates:
# #         return None

# #     # exploration
# #     if random.random() < eps:
# #         return random.choice(candidates)

# #     # exploitation
# #     with torch.no_grad():
# #         qvals = []
# #         for a in candidates:
# #             s = encode_state(
# #                 G,X, a, node_features, budget_left, ucost
# #             ).to(device)
# #             qvals.append(Q(s).squeeze())

# #         return candidates[int(torch.argmax(torch.stack(qvals)))]

# # def encode_state(G, X, a, node_features, budget_left, costdict):
# #     feat = []

# #     # action-specific features
# #     feat.extend(node_features[a])        # 64-d

# #     # budget-related state
# #     feat.append(costdict[a])             # action cost
# #     feat.append(budget_left)             # remaining budget
# #     feat.append(len(X))                  # seeds selected so far

# #     return torch.tensor(feat, dtype=torch.float32)

# # def compute_marginal_reward(G, X_prev, X_next, budgetdict, phi=1.0):
# #     """
# #     Computes marginal reward for RL:
# #     - marginal profit = new profit from activated nodes
# #     - marginal fairness = increase in fairness
# #     Returns:
# #         r_t: total marginal reward (profit + phi * fairness increase)
# #         marginal_profit: profit part
# #     """
# #     # Profit for previous set
# #     _, profit_prev = ic_bfs(G, X_prev, budgetdict)
# #     fairness_prev = fairness_from_activated(G, X_prev, budgetdict)

# #     # Profit for current set
# #     _, profit_next = ic_bfs(G, X_next, budgetdict)
# #     fairness_next = fairness_from_activated(G, X_next, budgetdict)

# #     # Marginal profit and fairness
# #     marginal_profit = profit_next - profit_prev
# #     marginal_fairness = fairness_next - fairness_prev
# #     marginal_profit = max(marginal_profit, 0.0)
# #     # Total RL reward
# #     r_t = marginal_profit + phi * marginal_fairness

# #     return r_t, marginal_profit


# # def train_dq4fairim(
# #     budget,
# #     episodes=100,
# #     alpha=1e-3,
# #     eps_start=1.0,
# #     memory_size=10000,
# #     phi=1.0,
# #     m=1000,
# #     eps_min=0.05,
# #     eps_decay=0.995,
# #     batch_size=32,
# #     gamma=0.9,
# #     device="cpu",
# # ):

# #     state_dim = 67
# #     Q = QNetwork(state_dim).to(device)
# #     optimizer = optim.Adam(Q.parameters(), lr=alpha)
# #     memory = deque(maxlen=memory_size)
    
# #     costdict=dict()
# #     budgetdict=dict()
# #     eps = eps_start
# #     maxpro=0
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     totpro=0


    

# #     for ep in range(episodes):
        
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         visdict.clear()

# #         budget=totb
# #         totprofit=0
# #         mincost=50

# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((1,12))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))

# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         # ubudget=dict()
# #         # ucost=dict()
        
# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   


# #         node_features = structure2vec(Graph,ucost,ubudget)
# #         node2idx = {node: i for i, node in enumerate(Graph.nodes())}
# #         # Reset visdict at the start of the episode
# #         for v in Graph.nodes():
# #             visdict[v] = 0

# #         X = set()         # selected seeds
# #         R_prev = 0.0      # cumulative reward
# #         totprofit = 0     # total profit

# #         while budget >= mincost:
# #     # Select action using epsilon-greedy policy
# #             a_t = greedy_action(Q, Graph, X, blocked, eps, node_features,budget,ucost, device)
# #     #             Q, G, X, blocked, eps,
# #     # node_features, budget_left, ucost, device
# #             if a_t is None:
# #                 break

# #             a_t_cost = ucost[a_t]
# #             a_t_budget = ubudget[a_t]

# #     # Skip nodes that exceed remaining budget
# #             if budget < a_t_cost:
# #                 blocked.add(a_t)
# #                 continue

# #     # Apply action
# #             budget -= a_t_cost
# #             visdict[a_t] = 1

# #     # Update profit (budget gained minus cost)
# #             totprofit += (a_t_budget - a_t_cost)

# #     # Next state
# #             X_next = X | {a_t}

# #     # Compute RL-safe reward: influence + fairness
# # # Compute true marginal reward
# #             r_t, marginal_profit = compute_marginal_reward(Graph, X, X_next, ubudget, phi)

# # # Update cumulative profit only with marginal profit
# #             totprofit += marginal_profit


# #     # Terminal condition
# #             terminal = budget <= 0 or a_t is None

# #     # Store transition in replay memory
# #             memory.append((
# #         Graph,
# #         X.copy(),
# #         a_t,
# #         r_t,
# #         X_next.copy(),
# #         terminal,
# #         node_features.copy(),
# #         node2idx.copy()
# #             ))

# #     # Move to next state
# #             X = X_next

# #     # DQN update every 5 steps
# #         if count % 2 == 0 and len(memory) >= batch_size:
# #                 batch = random.sample(memory, batch_size)
# #                 loss = 0
# #                 for (G_s, X_s, a_s, r_s, X_next_s, term_s, node_features_s, node2idx_s) in batch:
# #                     s = encode_state(G_s, X_s, a_s, node_features_s,budget,ucost).to(device)
# #                     # , X, a, node_features, budget_left, costdict
# #                     qs = Q(s)

# #                     if term_s:
# #                      y = torch.tensor(r_s, dtype=torch.float32, device=device)
# #                     else:
# #                         nextqs = []
# #                         for V in G_s.nodes():
# #                             if V not in X_next_s:
# #                                 s_next = encode_state(G_s, X_next_s, V, node_features_s,budget,ucost).to(device)
# #                                 nextqs.append(Q(s_next))
# #                         y = r_s + gamma*(torch.max(torch.stack(nextqs))) if nextqs else torch.tensor(r_s, dtype=torch.float32, device=device)

# #                     loss += (y - qs).pow(2)

# #                 loss = loss / batch_size
# #                 optimizer.zero_grad()
# #                 loss.backward()
# #                 optimizer.step()

# #         print("nodes are: ",X)
# #         eps = max(eps * eps_decay, eps_min)
# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)
# #         maxpro=max(maxpro,max(totprofit,profit))
# #         totpro+=totprofit
# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print("maxpro is:",maxpro)
# #         print("profit per id id",totprofit)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")

# #     return Q



# # def test_dq4fairim(
# #     t1,
# #     budget,
# #     episodes,
# #     Q,
# #     phi=1.0,
# #     m=1000,
# #     device="cpu"
# # ):


# #     blocked=set()
# #     mincost = 50

# #     mincost=50
# #     visdict.clear()
# #     budgetdict=dict()
# #     costdict=dict()
# #     tob=budget


# #     costdict=dict()
# #     budgetdict=dict()

# #     maxpro=-1
# #     maxout=-1
# #     maxfair=-1
# #     sumout=0
# #     sumfair=0
# #     count=0
# #     totprofit=0
# #     a_t_budget=0
# #     a_t_cost=0
# #     totb=budget
# #     sumpro=0

    

# #     for ep in range(episodes):
 
# #         communitydict.clear()
# #         costdict.clear()
# #         budgetdict.clear()
# #         budget=totb
# #         totprofit=0
# #         mincost=50
# #         visdict.clear()
# #         blocked=set()

# #         count+=1
# #         print(f"\n=== Episode {ep} ===")

# #         subgraphno = random.choice((13,20))
# #         base_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}.graphml"
# #         Graph = nx.read_graphml(base_path1)
# #         Graph = nx.relabel_nodes(Graph, lambda x: int(x))


# #         majority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/majority'
# #         minority_path=fr'/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{subgraphno}_by_community/minority'
# #         ubudget={}
# #         ucost={}

# #         for filename in os.listdir(majority_path):
# #          file = os.path.join(majority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]

# #             communitydict.update({f'majority {filename}':C_nodes})    
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'majority {filename}':C_nodes})               

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 costs = [int(line.strip()) for line in f]
# #             costdict.update({f'majority {filename}':C_nodes})            


# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j



# #         for filename in os.listdir(minority_path):
# #          file = os.path.join(minority_path, filename)
# #          if 'nodes' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 nodes = [int(line.strip()) for line in f]
# #             communitydict.update({f'minority {filename}':C_nodes})    

# #          if 'cost' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #             costdict.update({f'miniority {filename}':C_nodes})            
            
# #          if 'budget' in file:
# #             with open(file) as f:
# #                 C_nodes = list(int(line.strip()) for line in f)
# #                 f.seek(0)
# #                 budgets = [int(line.strip()) for line in f]
# #             budgetdict.update({f'minority {filename}':C_nodes})   

# #         for i, j in zip(nodes, budgets):
# #             ubudget[i] = j
# #         for i, j in zip(nodes, costs):
# #             ucost[i] = j
  

# #         node_features = structure2vec(Graph,ucost,ubudget)


# #         X = set()
# #         R_prev = 0.0
# #         eps=0
# #         while budget >= mincost:

# #             a_t = greedy_action(Q, Graph, X, blocked,eps, node_features,budget,ucost, device)
            
# #             if a_t is None:
# #                 break
           
# #             for k,v in communitydict.items():
                    
# #                     if a_t in v:
# #                         a_t_comm=k
# #                         ind=v.index(a_t)

# #             for k,v in costdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_cost=v[ind]

# #             for k,v in budgetdict.items():
# #                     a_t_comm=a_t_comm.split()[0]
# #                     kk=k.split()[0]
# #                     if kk==a_t_comm:
# #                         a_t_budget=v[ind]

# #             if budget<a_t_cost :
# #                 blocked.add(a_t)
# #                 continue

# #             visdict[a_t]=1
# #             budget -= a_t_cost
# #             totprofit += (a_t_budget-a_t_cost)

# #             X_next = X | {a_t}

# #             R_t,R_t_profit = simfairic_safe(Graph, X_next,ubudget, phi)
# #             totprofit += R_t_profit
# #             rbudget=budget
    

# #             X = X_next          

# #         if totprofit>maxpro:
# #             resultant_seeds=X
# #             remaining_budget=rbudget
# #             final_subgraph=subgraphno
# #             maxpro=totprofit

# #         outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)


# #         maxpro=max(profit,maxpro)
# #         sumpro+=profit

# #         sumout+=outreach
# #         sumfair+=fairness
# #         maxout=max(outreach,maxout)
# #         maxfair=max(fairness,maxfair)
# #         print(f"maximum outreach is: {maxout}")
# #         print(f"average outreach is: {sumout/(ep+1)}")
# #         print(f"maximum fairness is: {maxfair}")
# #         print(f"average fairness is: {sumfair/(ep+1)}")


# #     cost_path1 = f"/home/hp/Desktop/reinforcement-learning/subgraphs/Facebook_{final_subgraph}_cost.txt"
# #     def read_node_cost(file_path):

# #         node_list = []
# #         cost_dict = {}

# #         with open(file_path, 'r') as f:
# #             for line in f:
# #                     parts = line.strip().split()
# #                     if len(parts) != 2:
# #                         continue  
# #                     node, cost = parts
# #                     node = int(node)
# #                     cost = float(cost) 

# #                     node_list.append(node)
# #                     cost_dict[node] = cost

# #         return   cost_dict
    
# #     costdict=read_node_cost(cost_path1)
# #     print(subgraphno)
# #     t2=time.time()
# #     resultant_seeds= X
# #     cost=0
# #     for i in resultant_seeds:
# #         cost+=ucost[i]

# #     print("cost is ",cost)
# #     save_results_to_excel(
# #     file_path="/home/hp/Desktop/reinforcement-learning/results-crosswalk.ods",
# #     budget=tob,
# #     avg_profit_earned=sumpro/episodes,
# #     max_profit_earned=maxpro,
# #     seed_set=resultant_seeds,
# #     seed_set_size=len(resultant_seeds),
# #     seed_set_cost=cost,
# #     remaining_budget=remaining_budget,
# #     outreach=maxout,
# #     fairness=maxfair,
# #     execution_time=t2-t1,
# #     rl=episodes
# #         )


# # budgets=[500,1000,1500,2000,2500,3000]
# # for budget in budgets:
# #     q=train_dq4fairim(budget)
# #     t1=time.time()
# #     test_dq4fairim(t1,budget,50,q)






# import networkx as nx
# import random
# import numpy as np
# import os
# from collections import deque
# import torch
# import torch.nn as nn
# import torch.optim as optim
# from collections import defaultdict
# import pandas as pd
# import time

# bpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_budget.txt"

# ubudget = {}
# with open(bpath, 'r') as f:
#         for line in f:
#             # Skip empty lines
#             if not line.strip():
#                 continue
#             parts = line.strip().split()
#             if len(parts) != 2:
#                 print(f"Skipping malformed line: {line}")
#                 continue
#             node, budget = parts
#             try:
#                 ubudget[int(node)] = float(budget)
#             except ValueError:
#                 print(f"Skipping line with invalid number: {line}")
#                 continue


# cpath=r"/home/hp/Desktop/reinforcement-learning/profit-maxi/facebook/main_graph/main_graph_cost.txt"

# ucost = {}
# with open(cpath, 'r') as f:
#         for line in f:
#             # Skip empty lines
#             if not line.strip():
#                 continue
#             parts = line.strip().split()
#             if len(parts) != 2:
#                 print(f"Skipping malformed line: {line}")
#                 continue
#             node, cost = parts
#             try:
#                 ucost[int(node)] = float(budget)
#             except ValueError:
#                 print(f"Skipping line with invalid number: {line}")
#                 continue


# def save_results_to_excel(
#     file_path,
#     budget,
#     avg_profit_earned,
#     max_profit_earned,
#     seed_set,
#     seed_set_size,
#     seed_set_cost,
#     remaining_budget,
#     outreach,
#     fairness,
#     execution_time,
#     rl
# ):
#     """
#     Saves experiment results to an Excel file (LibreOffice compatible).
#     Appends new rows automatically.
#     """

#     # Prepare row data
#     data = {
#         "Budget": budget,
#         "AVg Profit Earned": avg_profit_earned,
#         "Max Profit Earned": max_profit_earned,
#         "Seed Set": str(seed_set),
#         "Seed Set Size": seed_set_size,
#         "Seed Set Cost": seed_set_cost,
#         "Remaining Budget": remaining_budget,
#         "Outreach": outreach,
#         "Fairness": fairness,
#         "Execution Time": execution_time,
#         "RL": rl
#     }

#     df_new = pd.DataFrame([data])

#     # If file exists, append; otherwise create
#     if os.path.exists(file_path):
#         df_existing = pd.read_excel(file_path)
#         df_final = pd.concat([df_existing, df_new], ignore_index=True)
#     else:
#         df_final = df_new

#     # Save to Excel
#     df_final.to_excel(file_path, index=False)

#     print("Results saved successfully.")


# communitydict=dict()
# visdict=defaultdict(int)

# def read_pairs(filename):
#     pairs = set()
#     with open(filename, 'r') as f:
#         for line in f:
#             a, b = map(int, line.split())
#             pairs.add((a, b))
#     return pairs

# class QNetwork(nn.Module):
#     def __init__(self, state_dim, hidden_dim=128):
#         super().__init__()
#         self.net = nn.Sequential(
#             nn.Linear(state_dim, hidden_dim),
#             nn.ReLU(),
#             nn.Linear(hidden_dim, hidden_dim),
#             nn.ReLU(),
#             nn.Linear(hidden_dim, 1)  # Q(s,a)
#         )

#     def forward(self, x):
#         return self.net(x)

# def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
#     active = set(seed_set)
#     queue = deque(seed_set)
#     v_budget=0

#     while queue:
#         u = queue.popleft()
        
#         for v in G.neighbors(u):
#             if v not in active and visdict[v]==0:
#                 if random.random() < p:
#                     visdict[v]=1
#                     v_budget=budgetdict[v]
#                     active.add(v)
#                     profit+=v_budget
#                     queue.append(v)

#     return active,profit

# def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
#     if dummy_seeds is None:
#         dummy_seeds = set()
    
#     total_profit=0
#     total_spread = 0
#     total_fairness=0
#     full_seed_set = set(seed_set) | set(dummy_seeds)

#     for i in range(mc_runs):
#         visdict.clear()
#         activated,profit = ic_bfs(G, full_seed_set, budgetdict,p)
#         totnodes=len(G.nodes())
#         spread = len(activated - dummy_seeds)   
#         total_spread += spread/totnodes

#         fairnes=fairness_from_activated(G,activated,budgetdict)

#         total_fairness+=fairnes
#         total_profit+=profit
    
#     return total_spread / mc_runs,total_fairness / mc_runs,total_profit/mc_runs

# def fairness_from_activated(Graph, activated, budgetdict):
#     mini = float("inf")

#     for _, C_nodes in communitydict.items():
#         C_nodes_set = set(C_nodes)
#         common = C_nodes_set & activated

#         if not common:
#             continue

#         profit_common = sum(budgetdict[v] for v in common)
#         profit_total = sum(budgetdict[v] for v in C_nodes_set)

#         if profit_total > 0:
#             sigma_i = profit_common / profit_total
#             mini = min(mini, sigma_i)

#     return 0.0 if mini == float("inf") else mini
     
# def simfairic_safe(G, seed_set, reward_dict, phi=1.0, p=0.1):

#     # Run IC diffusion once
#     activated, influence_reward = ic_bfs(G, seed_set, reward_dict, p=p)

#     # Compute fairness deterministically from activated nodes
#     fair_score = fairness_from_activated(G, activated, reward_dict)

#     total_reward = influence_reward + phi * fair_score

#     return total_reward, influence_reward

# def avg_outreach_fairness(G,seed_set,m,budgetdict):
#     avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
#     return avg_outreach,avg_fairness,profit  



# def structure2vec(G, ucost, ubudget, dim=64, iters=3):
#     """
#     Simple, stable structure-aware node embedding for RL.
#     Includes degree, cost, and budget signals.
#     """
#     mu = {}
#     for v in G.nodes():
#         base = np.random.randn(dim - 3)
#         mu[v] = np.concatenate([
#             base,
#             [G.degree(v), ucost[v], ubudget[v]]
#         ])

#     for _ in range(iters):
#         mu_new = {}
#         for v in G.nodes():
#             neigh = list(G.neighbors(v))
#             if neigh:
#                 neigh_mean = np.mean([mu[u] for u in neigh], axis=0)
#             else:
#                 neigh_mean = mu[v]
#             mu_new[v] = np.tanh(neigh_mean)
#         mu = mu_new

#     return mu

# def greedy_action_refined(
#     Q, G, X, blocked, eps,
#     node_features, budget_left, ucost, ubudget, device
# ):
#     candidates = [
#         v for v in G.nodes()
#         if v not in X and v not in blocked and ucost[v] <= budget_left
#     ]

#     if not candidates:
#         return None

#     if random.random() < eps:
#         return random.choice(candidates)

#     with torch.no_grad():
#         qvals = []
#         for a in candidates:
#             # Using the refined encoder
#             s = encode_state_refined(
#                 G, X, a, node_features, budget_left, ucost, ubudget
#             ).to(device)
#             qvals.append(Q(s).squeeze())

#         return candidates[int(torch.argmax(torch.stack(qvals)))]

# def encode_state_refined(G, X, a, node_features, budget_left, ucost, ubudget):
#     """
#     Refined 68-dimensional state vector:
#     64 (S2V) + 1 (Cost) + 1 (Neighbor Potential) + 1 (ROI) + 1 (Budget Ratio)
#     """
#     feat = []
#     # 1. Structural Embedding (64-d)
#     feat.extend(node_features[a])
    
#     # 2. Action Cost (1-d)
#     a_cost = ucost[a]
#     feat.append(a_cost)
    
#     # 3. Neighbor Potential (1-d)
#     # Sum of budgets of neighbors not yet in seed set
#     neigh_potential = sum(ubudget[n] for n in G.neighbors(a) if n not in X)
#     feat.append(neigh_potential)
    
#     # 4. ROI Ratio (1-d)
#     feat.append(neigh_potential / a_cost if a_cost > 0 else 0)
    
#     # 5. Global Budget Context (1-d)
#     feat.append(budget_left)
    
#     return torch.tensor(feat, dtype=torch.float32)

# def train_dq4fairim_refined(budget_limit, episodes=500, phi=1.0):
#     device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
#     state_dim = 68 
    
#     # Initialize Main and Target Networks
#     Q_eval = QNetwork(state_dim).to(device)
#     Q_target = QNetwork(state_dim).to(device)
#     Q_target.load_state_dict(Q_eval.state_dict())
    
#     optimizer = optim.Adam(Q_eval.parameters(), lr=1e-4)
#     memory = deque(maxlen=20000)
    
#     eps = 1.0
#     gamma = 0.95 # Discount factor for future profit
    
#     for ep in range(episodes):
#         # ... [Insert your Graph/Community Loading Logic here] ...
#         subgraphno = random.randint(1, 12)
#         base_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}.graphml"
#         maj_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}_by_community/majority"
#         min_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}_by_community/minority"
        
#         # Load the graph object
#         Graph = nx.read_graphml(base_path)
#         Graph = nx.relabel_nodes(Graph, lambda x: int(x))
#         node_features = structure2vec(Graph, ucost, ubudget)
#         X = set()
#         current_budget = budget_limit
#         R_prev = 0
#         episode_experience = []

#         # SEED SELECTION PHASE
#         while current_budget >= 50: # Assuming 50 is min cost
#             a_t = greedy_action_refined(Q_eval, Graph, X, set(), eps, 
#                                         node_features, current_budget, ucost, ubudget, device)
#             if a_t is None: break
            
#             # State BEFORE action
#             s_t = encode_state_refined(Graph, X, a_t, node_features, current_budget, ucost, ubudget)
            
#             # Execute
#             cost_at = ucost[a_t]
#             current_budget -= cost_at
#             X_next = X | {a_t}
            
#             # Reward: Marginal Profit + (Phi * Marginal Fairness)
#             R_t, _ = simfairic_safe(Graph, X_next, ubudget, phi)
#             r_t = (R_t - R_prev) - cost_at # Net profit reward for this specific node
            
#             episode_experience.append((s_t, r_t, X_next, current_budget))
            
#             X = X_next
#             R_prev = R_t

#         # STORE IN GLOBAL MEMORY
#         for s, r, x_next, b_left in episode_experience:
#             memory.append((s, r, x_next, b_left))

#         # LEARNING PHASE (Outside the Budget Loop)
#         if len(memory) > 64:
#             batch = random.sample(memory, 64)
#             s_batch = torch.stack([b[0] for b in batch]).to(device)
#             r_batch = torch.tensor([b[1] for b in batch], dtype=torch.float32).to(device)
            
#             # Q-Learning Update
#             current_q = Q_eval(s_batch).squeeze()
            
#             # For simplicity in IM, we often treat rewards as immediate 
#             # or use Q_target for future state estimation:
#             with torch.no_grad():
#                 target_q = r_batch # Standard for IM where budget is finite
            
#             loss = nn.MSELoss()(current_q, target_q)
#             optimizer.zero_grad()
#             loss.backward()
#             optimizer.step()

#         # Update Target Network periodically
#         if ep % 10 == 0:
#             Q_target.load_state_dict(Q_eval.state_dict())
            
#         eps = max(eps * 0.99, 0.05)
#         print(f"Ep {ep} | Final Profit: {R_prev:.2f} | Eps: {eps:.2f}")

#     return Q_eval

# def load_community_data(maj_path, min_path):
#     ubudget = {}
#     ucost = {}
    
#     for path in [maj_path, min_path]:
#         if not os.path.exists(path): continue
#         for filename in os.listdir(path):
#             file_full = os.path.join(path, filename)
#             # Use a simple naming convention check
#             if 'nodes' in filename:
#                 with open(file_full) as f:
#                     nodes = [int(line.strip()) for line in f if line.strip()]
#                     # Store in communitydict for fairness calculation
#                     comm_name = f"{os.path.basename(path)}_{filename}"
#                     communitydict[comm_name] = nodes
#             elif 'budget' in filename:
#                 # Assuming node/budget alignment corresponds to the 'nodes' file order
#                 # or the file is node-budget pairs
#                 pass # Logic to map nodes to budgets
#     # ... (Complete mapping logic based on your specific file format)
#     return ubudget, ucost

# def test_dq4fairim(t1, budget_limit, episodes, Q, phi=1.0, m=1000, device="cpu"):
#     # Tracking variables
#     total_sum_profit = 0
#     total_sum_outreach = 0
#     total_sum_fairness = 0
    
#     overall_max_profit = -float('inf')
#     best_seed_set = set()
#     best_remaining_budget = 0
#     best_subgraph = None

#     Q.eval() # Set network to evaluation mode

#     for ep in range(episodes):
#         # Reset episode variables
#         current_budget = budget_limit
#         visdict.clear()
#         communitydict.clear()
#         blocked = set()
#         X = set()
        
#         # 1. Load Subgraph (Testing on subgraphs 13-20)
#         subgraphno = random.randint(13, 20)
#         base_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}.graphml"
#         majority_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}_by_community/majority"
#         minority_path = f"/home/hp/Desktop/reinforcement-learning/misc/esubgraphs/email_{subgraphno}_by_community/minority"
        
#         Graph = nx.read_graphml(base_path)
#         Graph = nx.relabel_nodes(Graph, lambda x: int(x))
        
#         # Helper to load node data efficiently
#         ubudget, ucost = load_community_data(majority_path, minority_path)
        
#         # 2. Get Structural Features
#         node_features = structure2vec(Graph, ucost, ubudget)

#         # 3. Seed Selection (Greedy via RL)
#         while current_budget >= 50:
#             # We use eps=0 for pure exploitation during testing
#             a_t = greedy_action_refined(Q, Graph, X, blocked, 0, node_features, 
#                                         current_budget, ucost, ubudget, device)
            
#             if a_t is None:
#                 break
            
#             node_cost = ucost[a_t]
#             if current_budget < node_cost:
#                 blocked.add(a_t)
#                 continue
            
#             # Update state
#             current_budget -= node_cost
#             X.add(a_t)
#             visdict[a_t] = 1

#         # 4. Evaluation via Monte Carlo
#         outreach, fairness, profit = avg_outreach_fairness(Graph, X, m, ubudget)
        
#         # Cumulative stats
#         total_sum_profit += profit
#         total_sum_outreach += outreach
#         total_sum_fairness += fairness
        
#         if profit > overall_max_profit:
#             overall_max_profit = profit
#             best_seed_set = X.copy()
#             best_remaining_budget = current_budget
#             best_subgraph = subgraphno

#         print(f"Test Ep {ep} | Subgraph {subgraphno} | Profit: {profit:.2f} | Outreach: {outreach:.4f}")

#     # 5. Final Calculations and Saving
#     t2 = time.time()
#     avg_profit = total_sum_profit / episodes
#     final_cost = sum(ucost[node] for node in best_seed_set) if best_seed_set else 0

#     save_results_to_excel(
#         file_path="/home/hp/Desktop/reinforcement-learning/results-profit.ods",
#         budget=budget_limit,
#         avg_profit_earned=avg_profit,
#         max_profit_earned=overall_max_profit,
#         seed_set=best_seed_set,
#         seed_set_size=len(best_seed_set),
#         seed_set_cost=final_cost,
#         remaining_budget=best_remaining_budget,
#         outreach=total_sum_outreach / episodes,
#         fairness=total_sum_fairness / episodes,
#         execution_time=t2 - t1,
#         rl=episodes
#     )


# budgets=[500,1000,1500,2000,2500,3000]
# for budget in budgets:
#     q=train_dq4fairim_refined(budget)
#     t1=time.time()
#     test_dq4fairim(t1,budget,720,q)
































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

# for i in range(1,61):
bpath=fr"/home/hp/Desktop/reinforcement-learning/profit-maxi/main_graph/main_graph_budget.txt"

ubudget = {}
with open(bpath, 'r') as f:
        for line in f:
            # Skip empty lines
            if not line.strip():
                continue
            parts = line.strip().split()
            if len(parts) != 2:
                print(f"Skipping malformed line: {line}")
                continue
            node, budget = parts
            try:
                ubudget[int(node)] = float(budget)
            except ValueError:
                print(f"Skipping line with invalid number: {line}")
                continue


cpath=fr"/home/hp/Desktop/reinforcement-learning/profit-maxi/main_graph/main_graph_cost.txt"

ucost = {}
with open(cpath, 'r') as f:
        for line in f:
            # Skip empty lines
            if not line.strip():
                continue
            parts = line.strip().split()
            if len(parts) != 2:
                print(f"Skipping malformed line: {line}")
                continue
            node, cost = parts
            try:
                ucost[int(node)] = float(budget)
            except ValueError:
                print(f"Skipping line with invalid number: {line}")
                continue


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


communitydict=dict()
visdict=defaultdict(int)

def read_pairs(filename):
    pairs = set()
    with open(filename, 'r') as f:
        for line in f:
            a, b = map(int, line.split())
            pairs.add((a, b))
    return pairs

class QNetwork(nn.Module):
    def __init__(self, state_dim, hidden_dim=128):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(state_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, 1)  # Q(s,a)
        )

    def forward(self, x):
        return self.net(x)


def ic_bfs(G, seed_set, budgetdict,p=0.1,profit=0):
    active = set(seed_set)
    queue = deque(seed_set)
    v_budget=0
    # p=random.choice([0.1,0.01,0.001])
    while queue:
        u = queue.popleft()
        
        for v in G.neighbors(u):
            if v not in active and visdict[v]==0:
                if random.random() < p:
                    visdict[v]=1
                    v_budget=budgetdict[v]
                    active.add(v)
                    profit+=v_budget
                    queue.append(v)

    return active,profit


def montecarloic(G, seed_set, mc_runs,budgetdict,dummy_seeds=None,p=0.1):
    if dummy_seeds is None:
        dummy_seeds = set()
    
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

        fairnes=fairness_from_activated(G,activated,budgetdict)

        total_fairness+=fairnes
        total_profit+=profit
    
    return total_spread / mc_runs,total_fairness / mc_runs,total_profit/mc_runs

def fairness_from_activated(Graph, activated, budgetdict):
    """
    Compute fairness score of activated nodes.
    sigma_i = sum(profit of activated nodes in community i) / sum(profit of all nodes in community i)
    Return minimum across communities.
    """
    mini = float("inf")

    for _, C_nodes in communitydict.items():
        C_nodes_set = set(C_nodes)
        common = C_nodes_set & activated

        if not common:
            continue

        profit_common = sum(budgetdict[v] for v in common)
        profit_total = sum(budgetdict[v] for v in C_nodes_set)

        if profit_total > 0:
            sigma_i = profit_common / profit_total
            mini = min(mini, sigma_i)

    # if no community had any activated nodes, return 0 fairness
    return 0.0 if mini == float("inf") else mini
     

def simfairic_safe(G, seed_set, reward_dict, phi=0.5,p=0.1):
    """
    RL-safe computation of reward combining influence and fairness.
    Returns:
        total_reward, influence_reward
    """
    # Run IC diffusion once
    activated, influence_reward = ic_bfs(G, seed_set, reward_dict, p=p)

    # Compute fairness deterministically from activated nodes
    fair_score = fairness_from_activated(G, activated, reward_dict)

    total_reward = influence_reward + phi * fair_score

    return total_reward, influence_reward


def avg_outreach_fairness(G,seed_set,m,budgetdict):
    avg_outreach,avg_fairness,profit=montecarloic(G,seed_set,m,budgetdict)
    return avg_outreach,avg_fairness,profit  



def structure2vec(G, ucost, ubudget, dim=64, iters=3):
    """
    Simple, stable structure-aware node embedding for RL.
    Includes degree, cost, and budget signals.
    """
    mu = {}
    for v in G.nodes():
        base = np.random.randn(dim - 3)
        mu[v] = np.concatenate([
            base,
            [G.degree(v), ucost[v], ubudget[v]]
        ])

    for _ in range(iters):
        mu_new = {}
        for v in G.nodes():
            neigh = list(G.neighbors(v))
            if neigh:
                neigh_mean = np.mean([mu[u] for u in neigh], axis=0)
            else:
                neigh_mean = mu[v]
            mu_new[v] = np.tanh(neigh_mean)
        mu = mu_new

    return mu

def greedy_action(
    Q, G, X, blocked, eps,
    node_features, budget_left, ucost, device
):
    # feasible actions only
    candidates = [
        v for v in G.nodes()
        if v not in X and v not in blocked and ucost[v] <= budget_left
    ]

    if not candidates:
        return None

    # exploration
    if random.random() < eps:
        return random.choice(candidates)

    # exploitation
    with torch.no_grad():
        qvals = []
        for a in candidates:
            s = encode_state(
                G,X, a, node_features, budget_left, ucost
            ).to(device)
            qvals.append(Q(s).squeeze())

        return candidates[int(torch.argmax(torch.stack(qvals)))]

def encode_state(G, X, a, node_features, budget_left, costdict):
    feat = []

    # action-specific features
    feat.extend(node_features[a])        # 64-d

    # budget-related state
    feat.append(costdict[a])             # action cost
    feat.append(budget_left)             # remaining budget
    feat.append(len(X))                  # seeds selected so far

    return torch.tensor(feat, dtype=torch.float32)



def train_dq4fairim(
    budget,
    episodes=720,
    alpha=1e-3,
    eps_start=1.0,
    memory_size=10000,
    phi=1.0,
    m=1000,
    eps_min=0.05,
    eps_decay=0.995,
    batch_size=32,
    gamma=0.95,
    device="cpu",
):

    state_dim = 67
    Q = QNetwork(state_dim).to(device)
    optimizer = optim.Adam(Q.parameters(), lr=alpha)
    memory = deque(maxlen=memory_size)
    
    costdict=dict()
    budgetdict=dict()
    eps = eps_start
    maxpro=0
    maxout=-1
    maxfair=-1
    sumout=0
    sumfair=0
    count=0
    totprofit=0
    a_t_budget=0
    a_t_cost=0
    totb=budget
    totpro=0
    tcost=0

    

    for ep in range(episodes):
        
        tcost=0
        communitydict.clear()
        costdict.clear()
        budgetdict.clear()
        visdict.clear()

        budget=totb
        totprofit=0
        mincost=50

        blocked=set()

        count+=1
        print(f"\n=== Episode {ep} ===")


        subgraphno = random.choice((1,10))
        base_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}.graphml"
        budget_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_budget.txt"
        cost_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_cost.txt"
        majority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_by_community/majority'
        minority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_by_community/minority'
        Graph = nx.read_graphml(base_path1)
        Graph = nx.relabel_nodes(Graph, lambda x: int(x))
        # ubudget=dict()
        # ucost=dict()
        
        for filename in os.listdir(majority_path):
         file = os.path.join(majority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                nodes = [int(line.strip()) for line in f]

            communitydict.update({f'majority {filename}':C_nodes})    
         if 'budget' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                budgets = [int(line.strip()) for line in f]
            budgetdict.update({f'majority {filename}':C_nodes})               

         if 'cost' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                costs = [int(line.strip()) for line in f]
            costdict.update({f'majority {filename}':C_nodes})            


        for i, j in zip(nodes, budgets):
            ubudget[i] = j
        for i, j in zip(nodes, costs):
            ucost[i] = j



        for filename in os.listdir(minority_path):
         file = os.path.join(minority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                nodes = [int(line.strip()) for line in f]
            communitydict.update({f'minority {filename}':C_nodes})    

         if 'cost' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
            costdict.update({f'miniority {filename}':C_nodes})            
            
         if 'budget' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                budgets = [int(line.strip()) for line in f]
            budgetdict.update({f'minority {filename}':C_nodes})   


        node_features = structure2vec(Graph,ucost,ubudget)
        node2idx = {node: i for i, node in enumerate(Graph.nodes())}
        # Reset visdict at the start of the episode
        for v in Graph.nodes():
            visdict[v] = 0

        X = set()         # selected seeds
        R_prev = 0.0      # cumulative reward
        totprofit = 0     # total profit

        while budget >= mincost:
    # Select action using epsilon-greedy policy
            a_t = greedy_action(Q, Graph, X, blocked, eps, node_features,budget,ucost, device)
    #             Q, G, X, blocked, eps,
    # node_features, budget_left, ucost, device
            if a_t is None:
                break

            a_t_cost = ucost[a_t]
            a_t_budget = ubudget[a_t]

    # Skip nodes that exceed remaining budget
            if budget < a_t_cost:
                blocked.add(a_t)
                continue

    # Apply action
            budget -= a_t_cost
            tcost+=a_t_cost
            visdict[a_t] = 1

    # Update profit (budget gained minus cost)
            totprofit += (a_t_budget - a_t_cost)

    # Next state
            X_next = X | {a_t}

    # Compute RL-safe reward: influence + fairness
            R_t, R_t_profit = simfairic_safe(Graph, X_next, ubudget, phi)
            r_t = R_t - R_prev
            R_prev = R_t
            totprofit += R_t_profit

    # Terminal condition
            terminal = budget <= 0 or a_t is None

    # Store transition in replay memory
            memory.append((
        Graph,
        X.copy(),
        a_t,
        r_t,
        X_next.copy(),
        terminal,
        node_features.copy(),
        node2idx.copy()
            ))

    # Move to next state
            X = X_next

    # DQN update every 5 steps
        if count % 2 == 0 and len(memory) >= batch_size:
                batch = random.sample(memory, batch_size)
                loss = 0
                for (G_s, X_s, a_s, r_s, X_next_s, term_s, node_features_s, node2idx_s) in batch:
                    s = encode_state(G_s, X_s, a_s, node_features_s,budget,ucost).to(device)
                    # , X, a, node_features, budget_left, costdict
                    qs = Q(s)

                    if term_s:
                     y = torch.tensor(r_s, dtype=torch.float32, device=device)
                    else:
                        nextqs = []
                        for V in G_s.nodes():
                            if V not in X_next_s:
                                s_next = encode_state(G_s, X_next_s, V, node_features_s,budget,ucost).to(device)
                                nextqs.append(Q(s_next))
                        y = r_s + gamma*(torch.max(torch.stack(nextqs))) if nextqs else torch.tensor(r_s, dtype=torch.float32, device=device)

                    loss += (y - qs).pow(2)

                loss = loss / batch_size
                optimizer.zero_grad()
                loss.backward()
                optimizer.step()

        print("nodes are: ",X)
        eps = max(eps * eps_decay, eps_min)
        outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)
        maxpro=max(maxpro,max(totprofit,profit))
        totpro+=totprofit
        sumout+=outreach
        sumfair+=fairness
        maxout=max(outreach,maxout)
        maxfair=max(fairness,maxfair)
        print("maxpro is:",maxpro)
        print("profit per id id",totprofit)
        print(f"maximum outreach is: {maxout}")
        print(f"average outreach is: {sumout/(ep+1)}")
        print(f"maximum fairness is: {maxfair}")
        print(f"average fairness is: {sumfair/(ep+1)}")

    return Q



def test_dq4fairim(
    t1,
    budget,
    episodes,
    Q,
    phi=1.0,
    m=1000,
    device="cpu"
):


    blocked=set()
    mincost = 50

    mincost=50
    visdict.clear()
    budgetdict=dict()
    costdict=dict()
    tob=budget


    costdict=dict()
    budgetdict=dict()

    maxpro=-1
    maxout=-1
    maxfair=-1
    sumout=0
    sumfair=0
    count=0
    totprofit=0
    a_t_budget=0
    a_t_cost=0
    totb=budget
    sumpro=0
    tcost=0

    

    for ep in range(episodes):
        
        tcost=0
        communitydict.clear()
        costdict.clear()
        budgetdict.clear()
        budget=totb
        totprofit=0
        mincost=50
        visdict.clear()
        blocked=set()

        count+=1
        print(f"\n=== Episode {ep} ===")


        subgraphno = random.choice((11,20))
        base_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}.graphml"
        budget_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_budget.txt"
        cost_path1 = f"/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_cost.txt"
        majority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_by_community/majority'
        minority_path=fr'/home/hp/Desktop/reinforcement-learning/profit-maxi/subgraphs/hab10k_{subgraphno}_by_community/minority'
        Graph = nx.read_graphml(base_path1)
        Graph = nx.relabel_nodes(Graph, lambda x: int(x))
        ubudget={}
        ucost={}

        for filename in os.listdir(majority_path):
         file = os.path.join(majority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                nodes = [int(line.strip()) for line in f]

            communitydict.update({f'majority {filename}':C_nodes})    
         if 'budget' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                budgets = [int(line.strip()) for line in f]
            budgetdict.update({f'majority {filename}':C_nodes})               

         if 'cost' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                costs = [int(line.strip()) for line in f]
            costdict.update({f'majority {filename}':C_nodes})            


        for i, j in zip(nodes, budgets):
            ubudget[i] = j
        for i, j in zip(nodes, costs):
            ucost[i] = j



        for filename in os.listdir(minority_path):
         file = os.path.join(minority_path, filename)
         if 'nodes' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                nodes = [int(line.strip()) for line in f]
            communitydict.update({f'minority {filename}':C_nodes})    

         if 'cost' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
            costdict.update({f'miniority {filename}':C_nodes})            
            
         if 'budget' in file:
            with open(file) as f:
                C_nodes = list(int(line.strip()) for line in f)
                f.seek(0)
                budgets = [int(line.strip()) for line in f]
            budgetdict.update({f'minority {filename}':C_nodes})   

        for i, j in zip(nodes, budgets):
            ubudget[i] = j
        for i, j in zip(nodes, costs):
            ucost[i] = j
  

        node_features = structure2vec(Graph,ucost,ubudget)


        X = set()
        R_prev = 0.0
        eps=0
        while budget >= mincost:

            a_t = greedy_action(Q, Graph, X, blocked,eps, node_features,budget,ucost, device)
            
            if a_t is None:
                break
           
            for k,v in communitydict.items():
                    
                    if a_t in v:
                        a_t_comm=k
                        ind=v.index(a_t)

            for k,v in costdict.items():
                    a_t_comm=a_t_comm.split()[0]
                    kk=k.split()[0]
                    if kk==a_t_comm:
                        a_t_cost=v[ind]

            for k,v in budgetdict.items():
                    a_t_comm=a_t_comm.split()[0]
                    kk=k.split()[0]
                    if kk==a_t_comm:
                        a_t_budget=v[ind]

            if budget<a_t_cost :
                blocked.add(a_t)
                continue

            visdict[a_t]=1
            tcost+=a_t_cost
            budget -= a_t_cost
            totprofit += (a_t_budget-a_t_cost)

            X_next = X | {a_t}

            R_t,R_t_profit = simfairic_safe(Graph, X_next,ubudget, phi)
            totprofit += R_t_profit
            rbudget=budget
    

            X = X_next          

        if totprofit>maxpro:
            resultant_seeds=X
            remaining_budget=rbudget
            final_subgraph=subgraphno
            maxpro=totprofit

        outreach,fairness,profit=avg_outreach_fairness(Graph, X, m,ubudget)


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



    print(subgraphno)
    t2=time.time()
    resultant_seeds= X
    cost=0
    # for i in resultant_seeds:
    #     cost+=ucost[i]

    # print("cost is ",cost)
    save_results_to_excel(
    file_path="/home/hp/Desktop/reinforcement-learning/results.ods",
    budget=tob,
    avg_profit_earned=sumpro/episodes,
    max_profit_earned=maxpro,
    seed_set=resultant_seeds,
    seed_set_size=len(resultant_seeds),
    seed_set_cost=tcost,
    remaining_budget=totb-tcost,
    outreach=maxout,
    fairness=maxfair,
    execution_time=t2-t1,
    rl=episodes
        )


budgets=[500,1000,1500,2000,2500,3000]
for budget in budgets:
    q=train_dq4fairim(budget)
    t1=time.time()
    test_dq4fairim(t1,budget,720,q)



















