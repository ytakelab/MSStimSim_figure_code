# Count Weakly Connected component max size. (Undirected Graph, and Simple Graph)
# disable edges between two cell types, and count max size of connected component.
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

# これらの二細胞種間の辺を削除することになる。
disable_celltypes_list = [

("PYR", "PYR"),
("PYR", "BAS"),
("PYR", "OLM"),
("PYR", "Glu"),
("PYR", "ACh"),
("PYR", "LS"),

("BAS", "BAS"),
("BAS", "Glu"),
("BAS", "GABA"),
("BAS", "ACh"),

("OLM", "Glu"),
("OLM", "GABA"),
("OLM", "ACh"),

("Glu", "GABA"),
("Glu", "ACh"),

("GABA", "ACh"),
("GABA", "LS"),

("ACh", "LS") 

]


for disable_celltypes in disable_celltypes_list:  # disable_celltypesに含まれる二細胞種間の辺は削除する。(繋がない)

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


    # 二細胞種間の辺を削除する。 
    if disable_celltypes == ("PYR", "PYR"):
        input_pyr_pyr = 0
    
    elif disable_celltypes == ("PYR", "BAS"):
        input_pyr_bas = 0
        input_bas_pyr = 0
    
    elif disable_celltypes == ("PYR", "OLM"):
        input_pyr_olm = 0
        input_olm_pyr = 0
    
    elif disable_celltypes == ("PYR", "Glu"):
        input_glu_pyr = 0
    
    elif disable_celltypes == ("PYR", "ACh"):
        input_ach_pyr = 0
    
    elif disable_celltypes == ("PYR", "LS"):
        input_pyr_ls = 0

    elif disable_celltypes == ("BAS", "BAS"):
        input_bas_bas = 0
    
    elif disable_celltypes == ("BAS", "Glu"):
        input_glu_bas = 0
    
    elif disable_celltypes == ("BAS", "GABA"):
        input_gaba_bas = 0
    
    elif disable_celltypes == ("BAS", "ACh"):
        input_ach_bas = 0

    elif disable_celltypes == ("OLM", "Glu"):
        input_glu_olm = 0
    
    elif disable_celltypes == ("OLM", "GABA"):
        input_gaba_olm = 0

    elif disable_celltypes == ("OLM", "ACh"):
        input_ach_olm = 0

    elif disable_celltypes == ("Glu", "GABA"):
        input_glu_gaba = 0
        input_gaba_glu = 0
    
    elif disable_celltypes == ("Glu", "ACh"):
        input_glu_ach = 0
        input_ach_glu = 0

    elif disable_celltypes == ("GABA", "ACh"):
        input_gaba_ach = 0
        input_ach_gaba = 0

    elif disable_celltypes == ("GABA", "LS"):
        input_ls_gaba = 0

    elif disable_celltypes == ("ACh", "LS"):
        input_ls_ach = 0 




    N = 1335 # total cells (vertex)  (0-1334)
    G = [set() for _ in range(N)]

    def add_edge(start_id_source, end_id_source, start_id_target, end_id_target, n_proj):
        # In each random projection, add each edges into Graph.
        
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









    # 単純無向グラフの「連結成分の最大サイズ」を求める

    vis = [False for _ in range(N)] #Falseは未訪問

    max_size = -1 # 連結成分の最大サイズ
    
    def check_around(v_id, G):
        
        global q, size
    
        for search_id in G[v_id]: 
            if not vis[search_id]:    # 訪問先の頂点がまだ未訪問であれば
                vis[search_id] = True   # 祖先(元々の始点の色)で染めて
                q.append(search_id)      # 新しくキューに入れる
                size += 1
    

    for start_id in range(N):  # 始点を0から順に回していく
        if vis[start_id]:      # 始点が既に訪問済みならばスキップ
            continue
        
        size = 1  # 連結成分のサイズ (その連結成分を構成する頂点の個数)
        
        vis[start_id] = True  # 始点と繋がっている連結成分を, 始点の色でこれから染めていく
        
        q = deque()  # FIFO
        
        q.append(start_id) # 頂点番号(始点)で入れる  
    
        while q:                            
            now_loc = q.popleft()                
        
            check_around(now_loc, G) # (今いる頂点番号, グラフ)
    
        max_size = max(max_size, size)
            
            
        
    print(disable_celltypes, max_size)  # 辺を削除した二細胞種と, そのときの連結成分の最大サイズ


