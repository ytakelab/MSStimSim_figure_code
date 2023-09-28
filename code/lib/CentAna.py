# Centrality Analysis

import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

def depict_plot(x_list, y_list, fig_title):
    """ x-axis: cell id (0 - N-1) ,  y-axis: centrality """
    plt.plot(x_list, y_list, linestyle = "None", marker='o')

    # depict vertical line in order to distinguish each cell types
    height_vertical = 5000
    for x_divide_line in [hpc_pyr_e, hpc_bas_e, hpc_olm_e, ms_gaba_e, ms_ach_e, ms_glu_e, ls_gaba_e]:
        plt.plot([x_divide_line for _ in range(height_vertical)], [i for i in range(height_vertical)], color = "black")

    ax = plt.gca()
    ax.spines['top'].set_color('none')
    ax.spines['right'].set_color('none')

    plt.title(f'{fig_title}', fontsize=18) 
    plt.xlabel('cell id',fontsize=18)
    plt.ylabel('centrality',fontsize=18)

    plt.ylim(0, 1.1 * max(y_list))

    plt.show()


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


# numbers of cells
ncells_p = 800
ncells_b = 200
ncells_o = 200
ncells_ms_gaba = 15
ncells_ms_ach = 35
ncells_ms_glu = 55
ncells_ls = 30


N = 1335 # total cells (vertex) cell id 0 - N-1













### Degree Centrality ###
outdeg_list = [0 for _ in range(N)] # outdeg[i] := out degree of cell id i
indeg_list = [0 for _ in range(N)] # indeg[i] := in degree of cell id i
deg_list = [0 for _ in range(N)] # deg[i] := degree of cell id i


# (distance data for Closeness centrality and Nodal Efficiency, and for Koenig centrality, Simbel centrality)
dist = [[10 ** 20 for col in range(N)] for row in range(N)]  # dist[x][y] := shortest path length from x to y.

# Adjacency matrix for PageRank , Katz (Directed)
A = [[0 for col in range(N)] for row in range(N)]  # A[i][j]=5  =>  There are 5 directed edges from i to j. (There can be multiple edges)

# Adjacency matrix for eigenvector centrality  (Undirected)
B = [[0 for col in range(N)] for row in range(N)]  # B[i][j]=1  =>  There is undirected edge between i and j.


def add_edges(start_id_source, end_id_source, start_id_target, end_id_target, n_proj, outdeg_list, indeg_list, deg_list, Double = False):
    # In each random projection, add edges between cells.
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:
            if Double:
                outdeg_list[source] += 2
                indeg_list[target] += 2
                deg_list[source] += 2
                deg_list[target] += 2
                A[source][target] += 2
            else:
                outdeg_list[source] += 1
                indeg_list[target] += 1
                deg_list[source] += 1
                deg_list[target] += 1
                A[source][target] += 1
            

            dist[source][target] = 1  # cost 1
            B[source][target] = 1  # Undirected matrix
            B[target][source] = 1
            



# connections from pyramidal to pyramidal
add_edges(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr, outdeg_list, indeg_list, deg_list, True)

# connections from pyramidal to basket
add_edges(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas, outdeg_list, indeg_list, deg_list, True)

# connections from pyramidal to OLM
add_edges(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm, outdeg_list, indeg_list, deg_list, True)

# connections from basket to pyramidal
add_edges(hpc_bas_s, hpc_bas_e, hpc_pyr_s, hpc_pyr_e, input_bas_pyr, outdeg_list, indeg_list, deg_list)

# connections from basket to basket
add_edges(hpc_bas_s, hpc_bas_e, hpc_bas_s, hpc_bas_e, input_bas_bas, outdeg_list, indeg_list, deg_list)

# connections from OLM to pyramidal
add_edges(hpc_olm_s, hpc_olm_e, hpc_pyr_s, hpc_pyr_e, input_olm_pyr, outdeg_list, indeg_list, deg_list)



# connections from GABA to Ach
add_edges(ms_gaba_s, ms_gaba_e, ms_ach_s, ms_ach_e, input_gaba_ach, outdeg_list, indeg_list, deg_list)

# connections from GABA to Glu
add_edges(ms_gaba_s, ms_gaba_e, ms_glu_s, ms_glu_e, input_gaba_glu, outdeg_list, indeg_list, deg_list)

# connections from Ach to GABA
add_edges(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba, outdeg_list, indeg_list, deg_list, True)

# connections from Ach to Glu
add_edges(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu, outdeg_list, indeg_list, deg_list, True)

# connections from Glu to GABA
add_edges(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba, outdeg_list, indeg_list, deg_list, True)

# connections from Glu to Ach
add_edges(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach, outdeg_list, indeg_list, deg_list, True)



# connections from Ach to OLM
add_edges(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm, outdeg_list, indeg_list, deg_list, True)

# connections from Ach to BAS
add_edges(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas, outdeg_list, indeg_list, deg_list, True)

# connections from Ach to PYR
add_edges(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr, outdeg_list, indeg_list, deg_list, True)

# connections from GABA to OLM
add_edges(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm, outdeg_list, indeg_list, deg_list)

# connections from GABA to BAS
add_edges(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas, outdeg_list, indeg_list, deg_list)

# connections from Glu to OLM
add_edges(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm, outdeg_list, indeg_list, deg_list, True)

# connections from Glu to BAS
add_edges(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas, outdeg_list, indeg_list, deg_list, True)

# connections from Glu to PYR
add_edges(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr, outdeg_list, indeg_list, deg_list, True)



# connections from pyramidal to LS
add_edges(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls, outdeg_list, indeg_list, deg_list, True)



# connections from LS to GABA
add_edges(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba, outdeg_list, indeg_list, deg_list)

# connections from LS to Ach
add_edges(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach, outdeg_list, indeg_list, deg_list)



# between same vertices
for i in range(N):
    dist[i][i] = 0





# x_list (x-asis)
cellid_list = [i for i in range(N)]

"""
depict_plot(cellid_list, outdeg_list, "Degree centrality (out degree)")
depict_plot(cellid_list, indeg_list, "Degree centrality (in degree)")
depict_plot(cellid_list, deg_list, "Degree centrality (degree of undirected graph)")
"""















"""
### Closeness Centrality and Nodal Efficiency ###

# calulate shortest path length between all vertex pairs (Floyd Warshall algorithm) (x:from, y:to, k:via)
for k in range(N):
    for x in range(N):
        for y in range(N):
            dist[x][y] = min(dist[x][y], dist[x][k] + dist[k][y])
    
    # progress print
    print(k)


# Closeness Centrality
closen_list = []  # closen_list[i] := closeness centrality of cell id i

for i in range(N):
    dist_sum = 0 # sum of shortest path length from vertex i to other vertices. 
    for j in range(N):

        dist_sum += dist[i][j]
    
    closen_list.append(1 / dist_sum)


# Nodal Efficiency
eff_list = [] # eff[i] := nodal efficiency of cell id i

for i in range(N):
    dist_sum = 0 # sum of reciprocal of shortest path length from vertex i to other vertices. 
    for j in range(N):

        if i == j:
            continue

        dist_sum += 1 / dist[i][j]
    
    eff_list.append(dist_sum / (N - 1))


depict_plot(cellid_list, closen_list, "Closeness centrality")
depict_plot(cellid_list, eff_list, "Nodal efficiency")
"""


















"""
### PageRank ###
P = [[0 for col in range(N)] for row in range(N)]  # (caution...!) P[i][j] := transition probability "from j to i ."

for i in range(N):
    for j in range(N):

        P[i][j] = A[j][i] / max(outdeg_list[j], 1)  # (caution...!) A[j][i] is counts of edges "j => i".


n_loop = 100
alpha = 0.85  # proportion of visiting vertex i via link (proportion of 1-alpha, visit i directly)
pagerank_list = [1/N for _ in range(N)]


for simcnt in range(n_loop):
    for i in range(N):
        p_visit_i = 0  # probabilty of visiting vertex i from vertex j.
        for j in range(N):

            p_visit_i += P[i][j] * pagerank_list[j]

        pagerank_list[i] = ((1 - alpha) / N) + alpha * p_visit_i
    
    print(simcnt)  # progress print

depict_plot(cellid_list, pagerank_list, "PageRank")
"""
















"""
### Eigenvector centrality made by me ###
def calc_L2norm(arr):
    # return L2 (Euclid) norm of vector arr
    sqsum = 0
    for elem in arr:
        sqsum += elem ** 2
    
    return sqsum ** (0.5)


def normalize_L2(arr):
    # return array after L2 normalization of arr.
    L2norm = calc_L2norm(arr)
    arr = [elem / L2norm for elem in arr]

    return arr

lamb = 250  # positive constant value (lambda)(eigenvalue of adjacency matrix) ?   This param have strong impact on result. 
eigen_list = [1/N for _ in range(N)]  # eigen_list[i] := eigenvector centrality of vertex i.
n_loop = 100

for simcnt in range(n_loop):
    for i in range(N):
        sum_around = 0  # sum of centrality of adjacent vertices of vertex i.
        for j in range(N):

            sum_around += B[i][j] * eigen_list[j]
        
        eigen_list[i] = sum_around / lamb
    
    eigen_list = normalize_L2(eigen_list)
    print(simcnt)  # progress print

depict_plot(cellid_list, eigen_list, "Eigenvector centrality")



### Eigenvector centrality by using networkX ###

E = []  # Undirected Edge set , if there is edge between a and b , this set has (a, b) or (b, a).  But, don't have (a, b) and (b, a) simultaneously.
# From adjacency matrix, convert Edge set.
for row in range(N):
    for col in range(row, N):
        if B[row][col]:
            E.append((row, col))

G = nx.Graph(E)
eigen_dict = nx.eigenvector_centrality(G)  # eigen_dict[i] := eigenvector centrality of vertex i
eigen_list = []

for v_id in range(N):
    eigen_list.append(eigen_dict[v_id])

depict_plot(cellid_list, eigen_list, "Eigenvector centrality")
"""














"""
### Koenig centrality, Simbel centrality ###
# calulate shortest path length between all vertex pairs (Floyd Warshall algorithm) (x:from, y:to, k:via)
for k in range(N):
    for x in range(N):
        for y in range(N):
            dist[x][y] = min(dist[x][y], dist[x][k] + dist[k][y])
    
    # progress print
    print(k)

# Koenig centrality
koenig_list = []  # koenig_list[i] := Koenig centrality of cell id i

for from_id in range(N):
    koenig_list.append(max(dist[from_id]))

# Simbel centrality
simbel_list = []  # simbel_list[i] := Simbel centrality of cell id i

for i in range(N):
    dist_sum = 0 # sum of shortest path length from vertex i to other vertices. 
    for j in range(N):

        if i == j:
            continue

        dist_sum += dist[i][j]
    
    simbel_list.append(dist_sum)


depict_plot(cellid_list, koenig_list, "Koenig centrality")
depict_plot(cellid_list, simbel_list, "Simbel centrality")
"""












### Katz centrality ###

katz_list = [1/N for _ in range(N)]  # katz_list[i] := Katz centrality of cell id i

A_binary = [[0 for col in range(N)] for row in range(N)]  # if A_binary[i][j] is 1 => There is edge from i to j. (0 or 1) (Directed with self-loop) (Not consider mulatiple edges)
for row in range(N):
    for col in range(N):

        if A[row][col] >= 1:
            A_binary[row][col] = 1

eigenvalues, eigenvector = np.linalg.eig(A_binary)

max_eigenvalue = max(eigenvalues)
alpha = 1 / max_eigenvalue

n_loop = 100

for simcnt in range(n_loop):

    for i in range(N):

        tmp_sum = 0
        for j in range(N):
            tmp_sum += A_binary[i][j] * katz_list[j]
        
        katz_list[i] = alpha * tmp_sum + 1
    
    print(simcnt)  # progress print



depict_plot(cellid_list, katz_list, "Katz centrality")
