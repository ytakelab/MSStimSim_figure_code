# Count Weakly Connected component. (Undirected Graph, and Simple Graph) in various projection (100% - 0%).
# 100% is normal full scale projections. 0 % is there are no projections.
import numpy as np
from collections import deque
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 24
plt.rcParams['figure.subplot.bottom'] = 0.15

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


# x-axis data of plot (magnification of numbers of projections)
x_plot = []
# y-axis data of plot (Numbers of weakly connected component)
y_plot = []

for proj_mag in range(0, 101):
    # proj_mag (%)

    # numbers of projections
    input_pyr_pyr = 25 * proj_mag // 100
    input_pyr_bas = 100 * proj_mag // 100
    input_pyr_olm = 10 * proj_mag // 100
    input_pyr_ls = 1 * proj_mag // 100

    input_bas_pyr = 50 * proj_mag // 100
    input_bas_bas = 60 * proj_mag // 100

    input_olm_pyr = 20 * proj_mag // 100

    input_gaba_ach = 10 * proj_mag // 100
    input_gaba_glu = 10 * proj_mag // 100
    input_gaba_olm = 174 * proj_mag // 100
    input_gaba_bas = 174 * proj_mag // 100

    input_ach_gaba = 10 * proj_mag // 100
    input_ach_glu = 10 * proj_mag // 100
    input_ach_olm = 31 * proj_mag // 100
    input_ach_bas = 31 * proj_mag // 100
    input_ach_pyr = 171 * proj_mag // 100

    input_glu_gaba = 10 * proj_mag // 100
    input_glu_ach = 10 * proj_mag // 100
    input_glu_olm = 54 * proj_mag // 100
    input_glu_bas = 54 * proj_mag // 100
    input_glu_pyr = 18 * proj_mag // 100

    input_ls_gaba = 10 * proj_mag // 100
    input_ls_ach = 10 * proj_mag // 100





    N = 1335 # total cells (vertex)  (0-1334)
    G = [set() for _ in range(N)]


    def add_edge(start_id_source, end_id_source, start_id_target, end_id_target, n_proj):
        """ In each random projection, add each edges into Graph."""
        
        for source in range(start_id_source, end_id_source + 1):
            target_list = np.random.randint(start_id_target, end_id_target + 1, n_proj)
            for target in target_list:

                if source == target:
                    continue

                G[source].add(target)
                G[target].add(source)    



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










    ### count connected component.

    # 単純無向グラフの「連結成分の個数」を求める

    vis = [False for _ in range(N)] #Falseは未訪問

    con = 0 #連結成分の個数 Connected Component
    
    def check_around(v_id, G):
        
        global q
    
        for search_id in G[v_id]: 
            if not vis[search_id]:    # 訪問先の頂点がまだ未訪問であれば
                vis[search_id] = True   # 祖先(元々の始点の色)で染めて
                q.append(search_id)      # 新しくキューに入れる
    

    for start_id in range(N):  # 始点を0から順に回していく
        if vis[start_id]:      # 始点が既に訪問済みならばスキップ
            continue
        
        con += 1
        
        vis[start_id] = True  # 始点と繋がっている連結成分を, 始点の色でこれから染めていく
        
        q = deque()  # FIFO
        
        q.append(start_id) # 頂点番号(始点)で入れる  
    
        while q:                            
            now_loc = q.popleft()                
        
            check_around(now_loc, G) # (今いる頂点番号, グラフ)
            
            
    
    x_plot.append(proj_mag)
    y_plot.append(con)





plt.plot(x_plot, y_plot, linestyle="None", marker='o', color = "black")

ax = plt.gca()
ax.spines['top'].set_color('none')
ax.spines['right'].set_color('none')

plt.title('Numbers of weakly connected component with various projection numbers') 
plt.xlabel('Proportion of projections (%)')
plt.ylabel('Weakly connected component')

#plt.grid(which="both") # depict grid. "both" is x and y axis grid.

plt.show()


# data output for csv
for x, y in zip(x_plot, y_plot):
    print(f"{x},{y}")