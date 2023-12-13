# Calculate Small-world-ness of designed network compared with random network.

import numpy as np
from collections import deque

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



### Non-weighted Simple Undirected Grpah ###

N = 1335 # total cells (vertex)  (id 0-1334)
G = [set() for _ in range(N)]  # design network

# dist[x][y] := shortest path length from x to y
dist = [[10 ** 20 for col in range(N)] for row in range(N)]
dist_rand = [[10 ** 20 for col in range(N)] for row in range(N)]

# A[i][j] is 1 => There is edge between i and j.
A = [[0 for col in range(N)] for row in range(N)]
A_rand = [[0 for col in range(N)] for row in range(N)]


def add_edge(start_id_source, end_id_source, start_id_target, end_id_target, n_proj):
    # Construct designed network
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:

            if source == target:
                continue

            G[source].add(target)
            G[target].add(source)

            dist[source][target] = 1
            dist[target][source] = 1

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

for i in range(N):
    dist[i][i] = 0            


###########################################################################
### Estimate p of random network ###

# Calculate average degree of designed network
k_sum = 0  # sum of degree
for i in range(N):
    k_sum += len(G[i])
k_design = k_sum / N  # average degree

# Calculate p of random network
p = k_design / (N - 1)

print(f"Random network p = {p:.3f}")

# Translate p into integer (ex. p = 0.144... -> 144)
p *= 1000
p = int(p)


###########################################################################
### Construct random network according to p  ###

G_rand = [set() for _ in range(N)]
for i in range(N):
    for j in range(i + 1, N):

        randnum = np.random.randint(1, 1001)
        if 1 <= randnum <= p:  # add edge between two cells in probability p
            G_rand[i].add(j)
            G_rand[j].add(i)

            dist_rand[i][j] = 1
            dist_rand[j][i] = 1

            A_rand[i][j] = 1
            A_rand[j][i] = 1

for i in range(N):
    dist_rand[i][i] = 0


###########################################################################
### Count connected component of designed network ###

vis = [False for _ in range(N)]
con = 0  # Connected Component
 
def check_around(v_id, G):    
    global q

    for search_id in G[v_id]: 
        if not vis[search_id]:
            vis[search_id] = True
            q.append(search_id)
 
for start_id in range(N):

    if vis[start_id]:
        continue  

    con += 1    
    vis[start_id] = True    
    q = deque()  # FIFO    
    q.append(start_id)  
 
    while q:                            
        now_loc = q.popleft()                     
        check_around(now_loc, G)
                
if con != 1:
    print("Sorry, This designed network was not connected.")
    exit()
else:
    print("OK, Design network was connected.")


###########################################################################
### Count connected component of random network ###

vis = [False for _ in range(N)]
con = 0  # Connected Component
 
for start_id in range(N):

    if vis[start_id]:
        continue  

    con += 1    
    vis[start_id] = True    
    q = deque()  # FIFO    
    q.append(start_id)  
 
    while q:                            
        now_loc = q.popleft()                     
        check_around(now_loc, G_rand)

if con != 1:
    print("Sorry, This random network was not connected.")
    exit()
else:
    print("OK, Random network was connected.")


###########################################################################
### Average Shortest Path Length ###
print("Start calculating average shortest path length.")

# Calculate shortest path length between all vertices pairs <Floyd-Warshall> (x:from, y:to, k:via)
for k in range(N):
    for x in range(N):
        for y in range(N):
            dist[x][y] = min(dist[x][y], dist[x][k] + dist[k][y])
            dist_rand[x][y] = min(dist_rand[x][y], dist_rand[x][k] + dist_rand[k][y])
    
    # progress print
    print(k)

Sum_SPL = 0
Sum_SPL_rand = 0
for row in range(N):
    for col in range(N):

        if row == col:
            continue

        Sum_SPL += dist[row][col]
        Sum_SPL_rand += dist_rand[row][col]

Ave_SPL = Sum_SPL / (N**2 - N)
Ave_SPL_rand = Sum_SPL_rand / (N**2 - N)
print()
print(f"Average shortest path length of designed network = {Ave_SPL}")
print(f"Average shortest path length of random network = {Ave_SPL_rand}")
print()


###########################################################################
### Average Clustering Coefficient ###
print("Start calculating average clustering coefficient.")

# Calculate degree of each vertex.
k = [0 for _ in range(N)]  # k[i]:= degree of vertex i
k_rand = [0 for _ in range(N)]
for i in range(N):  # i is row of adjacency matrix.
    for col in range(N):
            k[i] += A[i][col]
            k_rand[i] += A_rand[i][col]


# Calculate clustering coefficient of vertex i.
Sum_C = 0  # sum of clustering coefficient of each vertex.
Sum_C_rand = 0

for i in range(N):
    # Designed
    if k[i] == 1 or k[i] == 0:
        C = 0
        Sum_C += C

    else:
        L = 0  # Sum of edges between adjacency vertices of i.
        for j in range(N):
            for h in range(N):
                
                # Form triangle of i-j-k
                L += A[i][j] * A[i][h] * A[j][h]
        
        L = L // 2  # L was counted twice.
        C = (2 * L) / (k[i] * (k[i] - 1))
        Sum_C += C
    
    # Random
    if k_rand[i] == 1 or k_rand[i] == 0:
        C = 0
        Sum_C_rand += C

    else:
        L = 0  # Sum of edges between adjacency vertices of i.
        for j in range(N):
            for h in range(N):
                
                # Form triangle of i-j-k
                L += A_rand[i][j] * A_rand[i][h] * A_rand[j][h]
        
        L = L // 2  # L was counted twice.
        C = (2 * L) / (k_rand[i] * (k_rand[i] - 1))
        Sum_C_rand += C

    # progress print
    print(i)

Ave_C = Sum_C / N
Ave_C_rand = Sum_C_rand / N
print()
print(f"Average clustering coefficient of designed network = {Ave_C}")
print(f"Average clustering coefficient of random netowork = {Ave_C_rand}")
print()

###########################################################################
### Calculate Small-World-ness ###

gamma = Ave_C / Ave_C_rand
lamb = Ave_SPL / Ave_SPL_rand

SW = gamma / lamb

print(f"gamma = {gamma}, lambda = {lamb}")
print(f"Small-world-ness = {SW}")  # if SW > 1 => Small world network