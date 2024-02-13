import numpy as np
import matplotlib.pyplot as plt
from collections import Counter
from random import choice

plt.rcParams["font.family"] = "Arial"
plt.rcParams['figure.subplot.bottom'] = 0.15


def log_plot(k, P_k, fig_title, log_setting, xlab = "Number of synapses in one cell"):
    """depict log or normal graph. x axis is k, y axis is P(k).
    k : degree,    P(k) : degree distribution """
    
    plt.plot(k, P_k, linestyle="None", marker='o')

    ax = plt.gca()
    ax.spines['top'].set_color('none')

    if log_setting:
        ax.set_yscale('log')
        ax.set_xscale('log')

    plt.title(f'{fig_title}') 
    plt.xlabel(f'{xlab}',fontsize=18)
    plt.ylabel('proportion',fontsize=18)

    #plt.grid(which="both") # depict grid. "both" is x and y axis grid.

    plt.show()




def hist_plot(k, fig_title, xlab):
    """depict histogram. x axis is k, y axis is counts.  k : degree """
    
    plt.hist(k, bins = 100, color = "black")

    ax = plt.gca()
    ax.spines['top'].set_color('none')
    ax.spines['right'].set_color('none')

    plt.title(f'{fig_title}',fontsize=8) 
    plt.xlabel(f'{xlab}',fontsize=8)
    plt.ylabel('count',fontsize=8)
    plt.tick_params(labelsize=8)

    plt.show()




### out-degree distribution (non-weighted)

k = [20, 110, 272, 292, 368, 506]  # out-degree
P_k = [0.172, 0.149, 0.599, 0.041, 0.011, 0.026]  # out-degree distribution
cnt_k = [230, 200, 800, 55, 15, 35]  # ex) There are 230 cells whose out-degree is 20. 

hist_k = []
for i in range(len(k)):
    for _ in range(cnt_k[i]):
        hist_k.append(k[i])

log_plot(k, P_k, "Out-degree distribution", False)
log_plot(k, P_k, "Out-degree distribution", True)
hist_plot(hist_k, "Out-degree distribution", "Out-degree")




### in-degree distribution  (non-weighted)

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


N = 1335 # total cells (vertex)
cnt_indeg = [0 for _ in range(N)]  # cnt_indeg[i] := in-degree of cell id i


def count_indeg(ncells_source, start_id_target, end_id_target, n_proj, cnt_indeg, Double = False):
    """ In each random projection, count in-degree of each cells."""
    
    for source in range(ncells_source):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:
            if Double:
                cnt_indeg[target] += 2
            else:
                cnt_indeg[target] += 1
    



# connections from pyramidal to pyramidal
count_indeg(ncells_p, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr, cnt_indeg, True)

# connections from pyramidal to basket
count_indeg(ncells_p, hpc_bas_s, hpc_bas_e, input_pyr_bas, cnt_indeg, True)

# connections from pyramidal to OLM
count_indeg(ncells_p, hpc_olm_s, hpc_olm_e, input_pyr_olm, cnt_indeg, True)

# connections from basket to pyramidal
count_indeg(ncells_b, hpc_pyr_s, hpc_pyr_e, input_bas_pyr, cnt_indeg)

# connections from basket to basket
count_indeg(ncells_b, hpc_bas_s, hpc_bas_e, input_bas_bas, cnt_indeg)

# connections from OLM to pyramidal
count_indeg(ncells_o, hpc_pyr_s, hpc_pyr_e, input_olm_pyr, cnt_indeg)



# connections from GABA to Ach
count_indeg(ncells_ms_gaba, ms_ach_s, ms_ach_e, input_gaba_ach, cnt_indeg)

# connections from GABA to Glu
count_indeg(ncells_ms_gaba, ms_glu_s, ms_glu_e, input_gaba_glu, cnt_indeg)

# connections from Ach to GABA
count_indeg(ncells_ms_ach, ms_gaba_s, ms_gaba_e, input_ach_gaba, cnt_indeg, True)

# connections from Ach to Glu
count_indeg(ncells_ms_ach, ms_glu_s, ms_glu_e, input_ach_glu, cnt_indeg, True)

# connections from Glu to GABA
count_indeg(ncells_ms_glu, ms_gaba_s, ms_gaba_e, input_glu_gaba, cnt_indeg, True)

# connections from Glu to Ach
count_indeg(ncells_ms_glu, ms_ach_s, ms_ach_e, input_glu_ach, cnt_indeg, True)



# connections from Ach to OLM
count_indeg(ncells_ms_ach, hpc_olm_s, hpc_olm_e, input_ach_olm, cnt_indeg, True)

# connections from Ach to BAS
count_indeg(ncells_ms_ach, hpc_bas_s, hpc_bas_e, input_ach_bas, cnt_indeg, True)

# connections from Ach to PYR
count_indeg(ncells_ms_ach, hpc_pyr_s, hpc_pyr_e, input_ach_pyr, cnt_indeg, True)

# connections from GABA to OLM
count_indeg(ncells_ms_gaba, hpc_olm_s, hpc_olm_e, input_gaba_olm, cnt_indeg)

# connections from GABA to BAS
count_indeg(ncells_ms_gaba, hpc_bas_s, hpc_bas_e, input_gaba_bas, cnt_indeg)

# connections from Glu to OLM
count_indeg(ncells_ms_glu, hpc_olm_s, hpc_olm_e, input_glu_olm, cnt_indeg, True)

# connections from Glu to BAS
count_indeg(ncells_ms_glu, hpc_bas_s, hpc_bas_e, input_glu_bas, cnt_indeg, True)

# connections from Glu to PYR
count_indeg(ncells_ms_glu, hpc_pyr_s, hpc_pyr_e, input_glu_pyr, cnt_indeg, True)



# connections from pyramidal to LS
count_indeg(ncells_p, ls_gaba_s, ls_gaba_e, input_pyr_ls, cnt_indeg, True)



# connections from LS to GABA
count_indeg(ncells_ls, ms_gaba_s, ms_gaba_e, input_ls_gaba, cnt_indeg)

# connections from LS to Ach
count_indeg(ncells_ls, ms_ach_s, ms_ach_e, input_ls_ach, cnt_indeg)




k_cnt_dict = Counter(cnt_indeg)  # k_cnt_dict[k] := counts of cells whose in-degree is k.

k = []  # in-degree
P_k = []  # in-degree distribution

# calculate degree distribution
for in_deg, cnts in k_cnt_dict.items():
    k.append(in_deg)
    P_k.append(cnts / N)



log_plot(k, P_k, "In-degree distribution", False)
log_plot(k, P_k, "In-degree distribution", True)
hist_plot(cnt_indeg, "In-degree distribution", "In-degree")



# calculate Average Degree (Directed Graph with multiple edges and self loop)
ave_deg = sum(cnt_indeg) / N  # sum(cnt_indeg) is total of in-degree. It is equal to total of edges.
print(f"Average degree of directed graph = {ave_deg}")







### Degree distribution as Undirected graph (non-weighted) ###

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


N = 1335 # total cells (vertex)
cnt_deg = [0 for _ in range(N)]  # cnt_deg[i] := degree of cell id i


def count_deg(start_id_source, end_id_source, start_id_target, end_id_target, n_proj, cnt_deg, Double = False):
    """ In each random projection, count degree of each cells as undirected graph."""
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:
            if Double:
                cnt_deg[source] += 2
                cnt_deg[target] += 2
            else:
                cnt_deg[source] += 1
                cnt_deg[target] += 1
    



# connections from pyramidal to pyramidal
count_deg(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr, cnt_deg, True)

# connections from pyramidal to basket
count_deg(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas, cnt_deg, True)

# connections from pyramidal to OLM
count_deg(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm, cnt_deg, True)

# connections from basket to pyramidal
count_deg(hpc_bas_s, hpc_bas_e, hpc_pyr_s, hpc_pyr_e, input_bas_pyr, cnt_deg)

# connections from basket to basket
count_deg(hpc_bas_s, hpc_bas_e, hpc_bas_s, hpc_bas_e, input_bas_bas, cnt_deg)

# connections from OLM to pyramidal
count_deg(hpc_olm_s, hpc_olm_e, hpc_pyr_s, hpc_pyr_e, input_olm_pyr, cnt_deg)



# connections from GABA to Ach
count_deg(ms_gaba_s, ms_gaba_e, ms_ach_s, ms_ach_e, input_gaba_ach, cnt_deg)

# connections from GABA to Glu
count_deg(ms_gaba_s, ms_gaba_e, ms_glu_s, ms_glu_e, input_gaba_glu, cnt_deg)

# connections from Ach to GABA
count_deg(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba, cnt_deg, True)

# connections from Ach to Glu
count_deg(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu, cnt_deg, True)

# connections from Glu to GABA
count_deg(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba, cnt_deg, True)

# connections from Glu to Ach
count_deg(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach, cnt_deg, True)



# connections from Ach to OLM
count_deg(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm, cnt_deg, True)

# connections from Ach to BAS
count_deg(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas, cnt_deg, True)

# connections from Ach to PYR
count_deg(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr, cnt_deg, True)

# connections from GABA to OLM
count_deg(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm, cnt_deg)

# connections from GABA to BAS
count_deg(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas, cnt_deg)

# connections from Glu to OLM
count_deg(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm, cnt_deg, True)

# connections from Glu to BAS
count_deg(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas, cnt_deg, True)

# connections from Glu to PYR
count_deg(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr, cnt_deg, True)



# connections from pyramidal to LS
count_deg(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls, cnt_deg, True)



# connections from LS to GABA
count_deg(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba, cnt_deg)

# connections from LS to Ach
count_deg(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach, cnt_deg)




k_cnt_dict = Counter(cnt_deg)  # k_cnt_dict[k] := counts of cells whose degree is k.

k = []  # degree
P_k = []  # degree distribution

# calculate degree distribution
for deg, cnts in k_cnt_dict.items():
    k.append(deg)
    P_k.append(cnts / N)


log_plot(k, P_k, "Degree distribution", False)
log_plot(k, P_k, "Degree distribution", True)
hist_plot(cnt_deg, "Degree distribution", "Degree")












### Degree Distribution of Directed "weighted graph"  (Multiple edges and self-loop)   weight is NEURON simulator NetCon param ###

A_wei = [[0 for col in range(N)] for row in range(N)]  # A_wei[i][j] := sum of weight of from i to j. 

# boot trap of weight
dist = [100, 50, 50, 20, 20, 5, 5, 2, 2]
weight_list = [1, 1/3, 3, 1/10, 10, 1/30, 30, 1/100, 100]
boot = []
for i in range(len(dist)):
    for _ in range(dist[i]):
        boot.append(weight_list[i])   # boot is magnification


def count_weight(start_id_source, end_id_source, start_id_target, end_id_target, n_proj, Double, weight):
    # In each random projection, sum up each edge's weight as directed graph.
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:

            if Double:
                weight1, weight2 = weight
                A_wei[source][target] += weight1 * choice(boot)
                A_wei[source][target] += weight2 * choice(boot)

            else:
                weight1 = weight[0]
                A_wei[source][target] += weight1 * choice(boot)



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

# Histogram of weighted directed graph (weighted in-degree, weighted out-degree)
indeg_wei = [0 for _ in range(N)]  # indeg_wei[i] := weighted in-degree of cell id i
outdeg_wei = [0 for _ in range(N)]  # outdeg_wei[i] := weighted out-degree of cell id i

for source_id in range(N):
    outdeg = 0  # weighted out-degree of cell source_id

    for target_id in range(N):
        outdeg += A_wei[source_id][target_id]
    
    outdeg_wei[source_id] = outdeg

for target_id in range(N):
    indeg = 0  # weighted in-degree of cell target_id

    for source_id in range(N):
        indeg += A_wei[source_id][target_id]
    
    indeg_wei[target_id] = indeg


hist_plot(indeg_wei, "Weighted in-degree distribution", "Sum of synapse conductance in one cell (μS)")
hist_plot(outdeg_wei, "Weighted out-degree distribution", "Sum of synapse conductance in one cell (μS)")


# Log-log plot of P(kin), P(kout)
# simplified weighted in-degree, weighted out-degree.
for i in range(N):
    indeg_wei[i] = round(indeg_wei[i], 1)
    outdeg_wei[i] = round(outdeg_wei[i], 1)

kin_cnt_dict = Counter(indeg_wei)  # kin_cnt_dict[k] := counts of cells whose weighted in-degree is k.
kout_cnt_dict = Counter(outdeg_wei)  # kout_cnt_dict[k] := counts of cells whose weighted out-degree is k.

kin = []  # weighted degree
P_kin = []  # weighted degree distribution
kout = []
P_kout = []

# calculate degree distribution
for deg, cnts in kin_cnt_dict.items():
    kin.append(deg)
    P_kin.append(cnts / N)

for deg, cnts in kout_cnt_dict.items():
    kout.append(deg)
    P_kout.append(cnts / N)

log_plot(kin, P_kin, "Weighted in-degree distribution", True, "sum of synapse conductance in one cell (μS)")
log_plot(kout, P_kout, "Weighted out-degree distribution", True, "sum of synapse conductance in one cell (μS)")
