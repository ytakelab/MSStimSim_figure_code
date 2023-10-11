# Calculate clustering coefficient as a simplified undirected graph. (not have weight on edge) 

import numpy as np
import matplotlib.pyplot as plt
import csv
import statistics
from random import choice

# start and end cell id of each celltypes
hpc_pyr_s = 0    # start cell id
hpc_pyr_e = 799  # end cell id
hpc_bas_s = 800
hpc_bas_e = 999
hpc_olm_s = 1000
hpc_olm_e = 1199

ms_gaba_s = 1200
ms_gaba_e = 1214
ms_ach_s = 1215
ms_ach_e = 1249
ms_glu_s = 1250
ms_glu_e = 1304

ls_gaba_s = 1305
ls_gaba_e = 1334


# numbers of cells
ncells_p = 800
ncells_b = 200
ncells_o = 200
ncells_ms_gaba = 15
ncells_ms_ach = 35
ncells_ms_glu = 55
ncells_ls = 30


# numbers of projections
input_pyr_pyr = 25
input_pyr_bas = 100
input_pyr_olm = 10
input_pyr_ls = 1

input_bas_pyr = 50
input_bas_bas = 60

input_olm_pyr = 20

input_gaba_ach = 10
input_gaba_glu = 10
input_gaba_olm = 174
input_gaba_bas = 174

input_ach_gaba = 10
input_ach_glu = 10
input_ach_olm = 31
input_ach_bas = 31
input_ach_pyr = 171

input_glu_gaba = 10
input_glu_ach = 10
input_glu_olm = 54
input_glu_bas = 54
input_glu_pyr = 18

input_ls_gaba = 10
input_ls_ach = 10





N = 1335 # total cells (vertex)  (id 0-1334)
"""
A = [[0 for col in range(N)] for row in range(N)]  # 今回に関してはグラフを隣接行列で持つ方が適している。A[i][j] := 頂点i と 頂点j の間に辺が存在するなら1 

def add_edge(start_id_source, end_id_source, start_id_target, end_id_target, n_proj):
    # In each random projection, add each edges into Graph.
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:

            if source == target:
                continue

            A[source][target] = 1
            A[target][source] = 1


# connections from pyramidal to pyramidal
add_edge(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr)

# connections from pyramidal to basket
add_edge(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas)

# connections from pyramidal to OLM
add_edge(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm)

# connections from basket to pyramidal
add_edge(hpc_bas_s, hpc_bas_e, hpc_pyr_s, hpc_pyr_e, input_bas_pyr)

# connections from basket to basket
add_edge(hpc_bas_s, hpc_bas_e, hpc_bas_s, hpc_bas_e, input_bas_bas)

# connections from OLM to pyramidal
add_edge(hpc_olm_s, hpc_olm_e, hpc_pyr_s, hpc_pyr_e, input_olm_pyr)



# connections from GABA to Ach
add_edge(ms_gaba_s, ms_gaba_e, ms_ach_s, ms_ach_e, input_gaba_ach)

# connections from GABA to Glu
add_edge(ms_gaba_s, ms_gaba_e, ms_glu_s, ms_glu_e, input_gaba_glu)

# connections from Ach to GABA
add_edge(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba)

# connections from Ach to Glu
add_edge(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu)

# connections from Glu to GABA
add_edge(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba)

# connections from Glu to Ach
add_edge(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach)



# connections from Ach to OLM
add_edge(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm)

# connections from Ach to BAS
add_edge(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas)

# connections from Ach to PYR
add_edge(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr)

# connections from GABA to OLM
add_edge(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm)

# connections from GABA to BAS
add_edge(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas)

# connections from Glu to OLM
add_edge(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm)

# connections from Glu to BAS
add_edge(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas)

# connections from Glu to PYR
add_edge(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr)



# connections from pyramidal to LS
add_edge(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls)



# connections from LS to GABA
add_edge(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba)

# connections from LS to Ach
add_edge(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach)






# 各頂点の次数を計算しておく k[i]:=頂点iの次数
k = [0 for _ in range(N)]
for i in range(N):  # i は隣接行列のrow
    for col in range(N):
            k[i] += A[i][col]


    


# 頂点iのクラスタ係数を計算する 生物ネットワーク解析p47
C_list = []  # 各頂点のクラスタ係数が入っていく

for i in range(N):
    
    if k[i] == 1 or k[i] == 0:
        C = 0
        C_list.append(C)
        continue

    L = 0  # 頂点iの隣接頂点の間に張られている辺の本数
    for j in range(N):
        for h in range(N):
            
            # 頂点iが, 頂点jと頂点hに隣接していてなおかつ, 頂点jと頂点hの間に辺が存在するか
            L += A[i][j] * A[i][h] * A[j][h]
    
    L = L // 2  # Lは2倍カウントされているはず

    C = (2 * L) / (k[i] * (k[i] - 1))

    C_list.append(C)
    
    # progress print
    print(i)

print()








# 平均クラスタ係数
ave_cluster_coefficient = statistics.mean(C_list)
print(f"ave_cluster_coefficient = {ave_cluster_coefficient}")
SD = statistics.pstdev(C_list) # 標準偏差
print(f"SD = {SD}")

# Box plot
fig, ax = plt.subplots()
bp = ax.boxplot(C_list)
ax.set_xticklabels([''])
plt.title(f'Cluster coefficient (N = {N})')
plt.show()

# Save the cluster coefficient in list as .csv file 
with open("cluster_coefficient.csv", "w", newline = "") as f:
    csv.writer(f).writerow(C_list)







# test data (Average Cluster Coefficient is 0.685)
N = 9
A = [[0,1,0,1,1,0,0,0,0], 
     [1,0,1,1,0,0,0,0,0], 
     [0,1,0,1,0,0,0,0,0], 
     [1,1,1,0,1,0,0,0,0], 
     [1,0,0,1,0,1,0,1,0], 
     [0,0,0,0,1,0,1,1,1],
     [0,0,0,0,0,1,0,1,0],
     [0,0,0,0,1,1,1,0,1],
     [0,0,0,0,0,1,0,1,0]]
"""





# Calculate clustering coefficient as a simplified undirected graph. (have "weight" on edge) 

W = [[0 for col in range(N)] for row in range(N)]  # W[i][j] (= W[j][i]) := sum of weight of between i to j. 
A = [[0 for col in range(N)] for row in range(N)]  # If A[i][j] is 1, there is edge between i and j. 

# boot trap of weight
dist = [100, 50, 50, 20, 20, 5, 5, 2, 2]
weight_list = [1, 1/3, 3, 1/10, 10, 1/30, 30, 1/100, 100]
boot = []
for i in range(len(dist)):
    for _ in range(dist[i]):
        boot.append(weight_list[i])   # boot is magnification


def count_weight(start_id_source, end_id_source, start_id_target, end_id_target, n_proj, Double, weight):
    # In each random projection, sum up each edge's weight.
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:
            
            if source == target:
                continue
            
            A[source][target] = 1
            A[target][source] = 1

            if Double:
                weight1, weight2 = weight
                w1_boot = weight1 * choice(boot)
                w2_boot = weight2 * choice(boot)
                W[source][target] += w1_boot
                W[target][source] += w1_boot
                W[source][target] += w2_boot
                W[target][source] += w2_boot
                
            else:
                weight1 = weight[0]
                w1_boot = weight1 * choice(boot)                
                W[source][target] += w1_boot
                W[target][source] += w1_boot



# connections from pyramidal to pyramidal
count_weight(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr, True, [0.02e-3, 0.004e-3])

# connections from pyramidal to basket
count_weight(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas, True, [0.36e-3, 1.38e-5])

# connections from pyramidal to OLM
count_weight(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm, True, [0.36e-3, 0.7e-3])

# connections from basket to pyramidal
count_weight(hpc_bas_s, hpc_bas_e, hpc_pyr_s, hpc_pyr_e, input_bas_pyr, False, [0.72e-3])

# connections from basket to basket
count_weight(hpc_bas_s, hpc_bas_e, hpc_bas_s, hpc_bas_e, input_bas_bas, False, [4.5e-3])

# connections from OLM to pyramidal
count_weight(hpc_olm_s, hpc_olm_e, hpc_pyr_s, hpc_pyr_e, input_olm_pyr, False, [72e-3])



# connections from GABA to Ach
count_weight(ms_gaba_s, ms_gaba_e, ms_ach_s, ms_ach_e, input_gaba_ach, False, [1.0e-5])

# connections from GABA to Glu
count_weight(ms_gaba_s, ms_gaba_e, ms_glu_s, ms_glu_e, input_gaba_glu, False, [1.0e-5])

# connections from Ach to GABA
count_weight(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba, True, [23.8e-6, 6.71e-6])

# connections from Ach to Glu
count_weight(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu, True, [23.8e-6, 6.71e-6])

# connections from Glu to GABA
count_weight(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba, True, [2.0e-5, 2.0e-5])

# connections from Glu to Ach
count_weight(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach, True, [2.0e-5, 2.0e-3])



# connections from Ach to OLM
count_weight(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm, True, [23.8e-5, 6.71e-5])

# connections from Ach to BAS
count_weight(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas, True, [23.8e-5, 6.71e-5])

# connections from Ach to PYR
count_weight(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr, True, [23.8e-4, 6.71e-4])

# connections from GABA to OLM
count_weight(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm, False, [2.0e-4])

# connections from GABA to BAS
count_weight(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas, False, [2.0e-4])

# connections from Glu to OLM
count_weight(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm, True, [2.0e-5, 2.0e-4])

# connections from Glu to BAS
count_weight(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas, True, [2.0e-5, 2.0e-5])

# connections from Glu to PYR
count_weight(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr, True, [2.0e-5, 2.0e-5])



# connections from pyramidal to LS
count_weight(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls, True, [2.0e-4, 2.0e-4])



# connections from LS to GABA
count_weight(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba, False, [1.0e-6])

# connections from LS to Ach
count_weight(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach, False, [1.0e-5])



# s_list[i] := weighted degree (strength) of vertex i
s_list = []
for i in range(N):
    s = 0
    for j in range(N):
        s += W[i][j]
    s_list.append(s)


# k_list[i] := non-weighted degree of vertex i
k_list = []
for i in range(N):
    k = 0
    for j in range(N):
        k += A[i][j]
    k_list.append(k)



# C_list[i] := cluster coefficient of vertex i
C_list = [0 for _ in range(N)]

for i in range(N):
    triangle_weight = 0
    for j in range(N):
        for h in range(N):
            
            triangle_weight += (W[i][j] + W[i][h]) * (A[i][j] * A[i][h] * A[j][h]) / 2
    
    if s_list[i] * (k_list[i] - 1) == 0:
        C_list[i] = 0
    else:
        C_list[i] = triangle_weight / (s_list[i] * (k_list[i] - 1))

    print(i)  # progress print


# Average clustering coefficient
ave_cluster_coefficient = statistics.mean(C_list)
print(f"ave_cluster_coefficient (weighted) = {ave_cluster_coefficient}")
SD = statistics.pstdev(C_list)
print(f"SD = {SD}")

# Box plot
fig, ax = plt.subplots()
bp = ax.boxplot(C_list)
ax.set_xticklabels([''])
plt.title(f'Weighted cluster coefficient (N = {N})')
plt.show()

# Save the cluster coefficient in list as .csv file 
with open("cluster_coefficient_weighted.csv", "w", newline = "") as f:
    csv.writer(f).writerow(C_list)


