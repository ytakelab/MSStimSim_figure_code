import numpy as np
import statistics
import matplotlib.pyplot as plt


def add_edge(start_id_source, end_id_source, start_id_target, end_id_target, n_proj, Double = False):
    # Add each random projection into edge set.
    
    for source in range(start_id_source, end_id_source + 1):
        target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
        for target in target_list:
            
            if Double:
                
                E_undirect.append((min(source, target), max(source, target)))
                E_undirect.append((min(source, target), max(source, target)))
                
                E_direct.append((source, target))
                E_direct.append((source, target))
                
            else:
                
                E_undirect.append((min(source, target), max(source, target)))

                E_direct.append((source, target))
    


def construct_network_edges():

    # connections from pyramidal to pyramidal
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_pyr_s, hpc_pyr_e, input_pyr_pyr, True)

    # connections from pyramidal to basket
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_bas_s, hpc_bas_e, input_pyr_bas, True)

    # connections from pyramidal to OLM
    add_edge(hpc_pyr_s, hpc_pyr_e, hpc_olm_s, hpc_olm_e, input_pyr_olm, True)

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
    add_edge(ms_ach_s, ms_ach_e, ms_gaba_s, ms_gaba_e, input_ach_gaba, True)

    # connections from Ach to Glu
    add_edge(ms_ach_s, ms_ach_e, ms_glu_s, ms_glu_e, input_ach_glu, True)

    # connections from Glu to GABA
    add_edge(ms_glu_s, ms_glu_e, ms_gaba_s, ms_gaba_e, input_glu_gaba, True)

    # connections from Glu to Ach
    add_edge(ms_glu_s, ms_glu_e, ms_ach_s, ms_ach_e, input_glu_ach, True)



    # connections from Ach to OLM
    add_edge(ms_ach_s, ms_ach_e, hpc_olm_s, hpc_olm_e, input_ach_olm, True)

    # connections from Ach to BAS
    add_edge(ms_ach_s, ms_ach_e, hpc_bas_s, hpc_bas_e, input_ach_bas, True)

    # connections from Ach to PYR
    add_edge(ms_ach_s, ms_ach_e, hpc_pyr_s, hpc_pyr_e, input_ach_pyr, True)

    # connections from GABA to OLM
    add_edge(ms_gaba_s, ms_gaba_e, hpc_olm_s, hpc_olm_e, input_gaba_olm)

    # connections from GABA to BAS
    add_edge(ms_gaba_s, ms_gaba_e, hpc_bas_s, hpc_bas_e, input_gaba_bas)

    # connections from Glu to OLM
    add_edge(ms_glu_s, ms_glu_e, hpc_olm_s, hpc_olm_e, input_glu_olm, True)

    # connections from Glu to BAS
    add_edge(ms_glu_s, ms_glu_e, hpc_bas_s, hpc_bas_e, input_glu_bas, True)

    # connections from Glu to PYR
    add_edge(ms_glu_s, ms_glu_e, hpc_pyr_s, hpc_pyr_e, input_glu_pyr, True)



    # connections from pyramidal to LS
    add_edge(hpc_pyr_s, hpc_pyr_e, ls_gaba_s, ls_gaba_e, input_pyr_ls, True)



    # connections from LS to GABA
    add_edge(ls_gaba_s, ls_gaba_e, ms_gaba_s, ms_gaba_e, input_ls_gaba)

    # connections from LS to Ach
    add_edge(ls_gaba_s, ls_gaba_e, ms_ach_s, ms_ach_e, input_ls_ach)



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

n_loop = 100

# For calculating average and SD.
E_undirect_values = []
E_direct_values = []
E_undirect_selfNG_values = []
E_direct_selfNG_values = []
E_undirect_multiNG_values = []
E_direct_multiNG_values = []
E_undirect_simple_values = []
E_direct_simple_values = []


for sim_id in range(n_loop):

    E_undirect = []  # Edge set of undirected graph. (vid_A, vid_B) and (vid_B, vid_A) is same, so in this time , (smaller_vid, bigger_vid).
    E_direct = []  # Edge set of directed graph.  (source, target) is distinguished from (target, source)



    construct_network_edges()

    print()
    print(f"Network construct simulation {sim_id + 1}")
    print()

    print("multiple edges OK, self-loops OK")
    print(f"Undirected : {len(E_undirect)}")
    print(f"Directed   : {len(E_direct)}")
    print()
    E_undirect_values.append(len(E_undirect))
    E_direct_values.append(len(E_direct))









    print("multiple egeds OK, self-loops NG")

    E_undirect_selfNG = 0
    E_direct_selfNG = 0

    for vid_a, vid_b in E_undirect:
        if vid_a == vid_b:
            continue
        else:
            E_undirect_selfNG += 1

    for source, target in E_direct:
        if source == target:
            continue
        else:
            E_direct_selfNG += 1

    print(f"Undirected : {E_undirect_selfNG}")
    print(f"Directed   : {E_direct_selfNG}")
    print()
    E_undirect_selfNG_values.append(E_undirect_selfNG)
    E_direct_selfNG_values.append(E_direct_selfNG)







    print("multiple egeds NG, self-loops OK")

    E_undirect_multiNG = 0
    E_direct_multiNG = 0

    exist_undirect = set()  # these egdes already exist. (in order to avoid multiple edges)
    exist_direct = set()

    for vid_a, vid_b in E_undirect:
        if (vid_a, vid_b) in exist_undirect:
            continue
        else:
            E_undirect_multiNG += 1
            exist_undirect.add((vid_a, vid_b))

    for source, target in E_direct:
        if (source, target) in exist_direct:
            continue
        else:
            E_direct_multiNG += 1
            exist_direct.add((source, target))


    print(f"Undirected : {E_undirect_multiNG}")
    print(f"Directed   : {E_direct_multiNG}")
    print()
    E_undirect_multiNG_values.append(E_undirect_multiNG)
    E_direct_multiNG_values.append(E_direct_multiNG)








    print("multiple egeds NG, self-loops NG")

    E_undirect_simple = 0
    E_direct_simple = 0

    exist_undirect = set()
    exist_direct = set()

    for vid_a, vid_b in E_undirect:
        
        if vid_a == vid_b:
            continue
        
        if (vid_a, vid_b) in exist_undirect:
            continue
        else:
            E_undirect_simple += 1
            exist_undirect.add((vid_a, vid_b))

    for source, target in E_direct:
        
        if source == target:
            continue
        
        if (source, target) in exist_direct:
            continue
        else:
            E_direct_simple += 1
            exist_direct.add((source, target))


    print(f"Undirected : {E_undirect_simple}")
    print(f"Directed   : {E_direct_simple}")
    print()
    E_undirect_simple_values.append(E_undirect_simple)
    E_direct_simple_values.append(E_direct_simple)





# Mean values and SD
def calc_meanSD(L, direction):
    
    mean = statistics.mean(L)
    SD = statistics.pstdev(L)
    
    if direction == "Undirected":
        mean_undirect.append(mean)
        SD_undirect.append(SD)
    elif direction == "Directed":
        mean_direct.append(mean)
        SD_direct.append(SD)
    else:
        print("Direction argument Error")
        exit()
    


mean_undirect = []   # mean of undirected graph (multiOK selfOK,  multiOK selfNG,  multiNG selfOK,  multiNG selfNG)
SD_undirect = []

mean_direct = []   # mean of directed graph (multiOK selfOK,  multiOK selfNG,  multiNG selfOK,  multiNG selfNG)
SD_direct = []

calc_meanSD(E_undirect_values, "Undirected")
calc_meanSD(E_undirect_selfNG_values, "Undirected")
calc_meanSD(E_undirect_multiNG_values, "Undirected")
calc_meanSD(E_undirect_simple_values, "Undirected")

calc_meanSD(E_direct_values, "Directed")
calc_meanSD(E_direct_selfNG_values, "Directed")
calc_meanSD(E_direct_multiNG_values, "Directed")
calc_meanSD(E_direct_simple_values, "Directed")



# print mean and SD value

print("Mean and SD value")
print()

print("multiple edges OK, self-loops OK")
print(f"Undirected : {mean_undirect[0]} ± {SD_undirect[0]}")
print(f"Directed   : {mean_direct[0]} ± {SD_direct[0]}")
print()

print("multiple edges OK, self-loops NG")
print(f"Undirected : {mean_undirect[1]} ± {SD_undirect[1]}")
print(f"Directed   : {mean_direct[1]} ± {SD_direct[1]}")
print()

print("multiple edges NG, self-loops OK")
print(f"Undirected : {mean_undirect[2]} ± {SD_undirect[2]}")
print(f"Directed   : {mean_direct[2]} ± {SD_direct[2]}")
print()

print("multiple edges NG, self-loops NG")
print(f"Undirected : {mean_undirect[3]} ± {SD_undirect[3]}")
print(f"Directed   : {mean_direct[3]} ± {SD_direct[3]}")
print()










# Visualize as a bar graph

x1 = [1, 2, 3, 4]  # location of left bar
x2 = [1.3, 2.3, 3.3, 4.3]  # location of right bar

label_x = ["multiple edges\nself-loops", "o\no", "o\nx", "x\no", "x\nx"]

error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
plt.bar(x1, mean_undirect, yerr = SD_undirect, color='b', error_kw = error_bar_set, width=0.3, label='Undirected', align="center")
plt.bar(x2, mean_direct, yerr = SD_direct,  color='g', error_kw = error_bar_set, width=0.3, label='Directed', align="center")

plt.legend(loc=1)  # right up

# Replace x-axis parameter into original label.
plt.xticks([0, 1.15, 2.15, 3.15, 4.15], label_x)


plt.title(f"Number of edges", size = 10, y = 1.0)
plt.gca().spines['right'].set_visible(False)
plt.gca().spines['top'].set_visible(False)

plt.show()
