# Count Strongly Connected component. (directed Graph, not always Simple Graph) in various projection (100% - 0%).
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
# y-axis data of plot (Numbers of strongly connected component)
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

    # 強連結成分分解(SCC) (Strongly Connected Component)

    # すべての頂点(頂点id 0～N-1)が探索済になるまで, 任意の頂点を始点としてDFSし, 
    # 帰りがけ順に, 頂点に1から番号をラベリングしていく。

    vis = set() # 探索済頂点集合
    label = [[-1, v_id]  for v_id in range(N)] # label[i]:= [頂点id i の頂点にラベルされた番号, 頂点id i]
    labeling_number = 1  # 次にラベリングするとき, 頂点にラベルする番号

    for s_id in range(N): # s_idはDFSの始点の頂点id

        if labeling_number == N + 1:  # 全頂点をラベリング済ならば終了
            break
        
        if s_id in vis:
            continue

        # DFS
        LIFO = []
        LIFO.append(s_id)
        
        while LIFO:
            now_id = LIFO[-1] # 帰りがけ順にラベルしたいため, ここではあえてpopしない。
            
            vis.add(now_id)
            
            Stop_Flag = True # 隣接頂点がすべて探索済で, スタックに追加する頂点が無いときTrue
            for ne_id in G[now_id]:
                
                if ne_id not in vis:
                    LIFO.append(ne_id)
                    Stop_Flag = False
            
            if Stop_Flag:
                if label[now_id][0] == -1:  # (!!注意!!)まだその頂点がラベリングされていなければ,
                    label[now_id][0] = labeling_number  # 帰りがけに頂点をラベリング
                    labeling_number += 1
                LIFO.pop()
            
                


    # 逆グラフを構成
    G2 = [set() for _ in range(N)]

    for from_id in range(N):
        for to_id in G[from_id]:
            
            G2[to_id].add(from_id) # 辺の向きを逆にする





    # 未探索の内, ラベルされている番号が最も大きい頂点(元のグラフで上流にある=逆グラフで下流にある)から, 
    # DFSをして, 辿った頂点集合が一つの強連結成分になる。

    SCC_list = []  # 各強連結成分の頂点集合が入って行く

    label.sort() # ラベルされている番号が最も大きい頂点が後ろに来る

    vis = set() # 探索済頂点集合

    while True:

        if len(vis) == N:  # 全頂点を探索済ならば終了
            break
    
        label_num, s_id = label.pop()  # s_idはDFSの始点の頂点id
        
        if s_id in vis:
            continue

        # DFS
        LIFO = []
        LIFO.append(s_id)
        SCC = set() # その強連結成分に含まれる頂点idが入って行く
        
        while LIFO:
            now_id = LIFO.pop()
            
            vis.add(now_id)
            SCC.add(now_id)
            
            for ne_id in G2[now_id]:
                
                if ne_id not in vis:
                    LIFO.append(ne_id)

        SCC_list.append(SCC)




    # 各強連結成分の頂点集合SCCはトポジカルソートされた順番でSCC_listに入っている (DAGの上流から下流へ)
    con = len(SCC_list)  # 強連結成分の個数

    x_plot.append(proj_mag)
    y_plot.append(con)
    print(proj_mag, con)  # out put results into command prompt.





plt.plot(x_plot, y_plot, linestyle="None", marker='o', color = "black")

ax = plt.gca()
ax.spines['top'].set_color('none')
ax.spines['right'].set_color('none')

plt.title('Numbers of strongly connected component with various projection numbers') 
plt.xlabel('Proportion of projections (%)')
plt.ylabel('Strongly connected component')

#plt.grid(which="both") # depict grid. "both" is x and y axis grid.

plt.show()


# data output for csv
for x, y in zip(x_plot, y_plot):
    print(f"{x},{y}")
