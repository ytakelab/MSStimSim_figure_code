import numpy as np
import matplotlib.pyplot as plt
from collections import Counter


def log_plot(k, P_k, fig_title, log_setting):
    """depict log or normal graph. x axis is k, y axis is P(k).
    k : degree,    P(k) : degree distribution """
    
    plt.plot(k, P_k, linestyle="None", marker='o')

    ax = plt.gca()
    ax.spines['top'].set_color('none')

    if log_setting:
        ax.set_yscale('log')
        ax.set_xscale('log')

    plt.title(f'{fig_title}') 
    plt.xlabel('Number of synapses in one cell',fontsize=18)
    plt.ylabel('proportion',fontsize=18)

    #plt.grid(which="both") # depict grid. "both" is x and y axis grid.

    plt.show()




def hist_plot(k, fig_title):
    """depict histogram. x axis is k, y axis is counts.  k : degree """
    
    plt.hist(k, bins = 100)

    ax = plt.gca()
    ax.spines['top'].set_color('none')
    ax.spines['right'].set_color('none')

    plt.title(f'{fig_title}') 
    plt.xlabel('Number of synapses in one cell',fontsize=18)
    plt.ylabel('counts',fontsize=18)

    plt.show()




### out degree distribution

k = [20, 110, 272, 292, 368, 506]  # out degree
P_k = [0.172, 0.149, 0.599, 0.041, 0.011, 0.026]  # out degree distribution

log_plot(k, P_k, "out degree distribution", False)
log_plot(k, P_k, "out degree distribution", True)
hist_plot(k, "out degree distribution")




### in degree distribution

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

k = []  # in degree
P_k = []  # in degree distribution

# calculate degree distribution
for in_deg, cnts in k_cnt_dict.items():
    k.append(in_deg)
    P_k.append(cnts / N)



log_plot(k, P_k, "in degree distribution", False)
log_plot(k, P_k, "in degree distribution", True)
hist_plot(k, "in degree distribution")



# calculate Average Degree (Directed Graph with multiple edges and self loop)
ave_deg = sum(cnt_indeg) / N  # sum(cnt_indeg) is total of in-degree. It is equal to total of edges.
print(f"Average degree of directed graph = {ave_deg}")







### Degree distribution as Undirected graph ###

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
hist_plot(k, "Degree distribution")