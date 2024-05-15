import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 12
plt.rcParams['figure.subplot.bottom'] = 0.15

def cross_correlogram():

    import matplotlib as mpl
    import matplotlib.pyplot as plt
    import numpy as np
    import random
    import os
    import glob



    start = -50    # ms
    end = 50
    bin = 1




    ncells_HPC = 1200
    ncells_MS = 105
    ncells_LS = 30



    # connection pattern

    connection_pattern = glob.glob("tmp/connection_mag/*.csv")

    connection_pattern = [os.path.split(filename)[1][:-4] for filename in connection_pattern ]



    for filename in connection_pattern:

        cell_typeA = filename.split("_")[0]      # cellA → cellB  projection
        cell_typeB = filename.split("_")[1]
        mag = filename.split("_")[2]
        sim_id = int(filename.split("_")[3])


        connection_array = np.loadtxt("tmp/connection_mag/" + f"{cell_typeA}_{cell_typeB}_{mag}_{sim_id}.csv", delimiter = ",")




        # spike time_stamp and cell_id

        csv_HPC = np.loadtxt("tmp/spike/" + f'spike_HPC{sim_id}.csv', delimiter=',')
        tvec_HPC = csv_HPC[0]
        idvec_HPC = csv_HPC[1]

        csv_MS = np.loadtxt("tmp/spike/" + f'spike_MS{sim_id}.csv', delimiter=',')
        tvec_MS = csv_MS[0]
        idvec_MS = csv_MS[1]
        idvec_MS += ncells_HPC

        csv_LS = np.loadtxt("tmp/spike/" + f'spike_LS{sim_id}.csv', delimiter=',')
        tvec_LS = csv_LS[0]
        idvec_LS = csv_LS[1]
        idvec_LS = idvec_LS + ncells_HPC + ncells_MS

        tvec = np.concatenate((tvec_HPC, tvec_MS, tvec_LS))
        idvec = np.concatenate((idvec_HPC, idvec_MS, idvec_LS))






        cell_A, cell_B = int(connection_array[0]), int(connection_array[1])
        if cell_typeA == "BAS": cell_A += 800
        elif cell_typeA == "OLM": cell_A += 1000
        elif cell_typeA == "GABA": cell_A += 1200
        elif cell_typeA == "ACh": cell_A += 1215
        elif cell_typeA == "Glu": cell_A += 1250
        elif cell_typeA == "LS": cell_A += 1305

        if cell_typeB == "BAS": cell_B += 800
        elif cell_typeB == "OLM": cell_B += 1000
        elif cell_typeB == "GABA": cell_B += 1200
        elif cell_typeB == "ACh": cell_B += 1215
        elif cell_typeB == "Glu": cell_B += 1250
        elif cell_typeB == "LS": cell_B += 1305

     # (HPC) 0-799 PYR     800-999 BAS     1000-1199 OLM         (MS) 1200-1214 GABA   1215-1249 ACh   1250-1304 Glu      (LS) 1305-1334 GABA


        time_stampA = np.array([])

        index_spikeA = np.where(idvec == cell_A)[0]
        for i in index_spikeA:
            time_stampA = np.append(time_stampA, tvec[i])


        time_stampB = np.array([])

        index_spikeB = np.where(idvec == cell_B)[0]
        for i in index_spikeB:
            time_stampB = np.append(time_stampB, tvec[i])



        dif = np.array([b - a for a in time_stampA for b in time_stampB ])
        dif = np.delete(dif, np.where(dif == 0)[0])
        dif = dif[(start <= dif) & (dif <= end)]




        # Delete side margin(x) of histogram and top margin(y).
        mpl.rcParams['axes.xmargin'] = 0
        mpl.rcParams['axes.ymargin'] = 0

        plt.hist(dif, bins = [i for i in np.arange(start, end + bin, bin)], color = "black")
        plt.xlabel("Spike time difference (ms)")
        plt.ylabel("Spike count")
        
        plt.xticks([i for i in range(start, end + 10, 10)])
        
        plt.gca().spines['right'].set_visible(False)
        plt.gca().spines['top'].set_visible(False)

        if cell_A == cell_B:
            corr_type = "Auto"
        else:
            corr_type = "Cross"

        plt.title(f"{corr_type}-correlogram {cell_typeA}[{cell_A}] → {cell_typeB}[{cell_B}]   weight × {mag} ")
        plt.savefig(f"tmp/correlogram/{cell_typeA}_{cell_typeB}_mag{mag}_{sim_id}.png")
        #plt.show()
        plt.close()
        
        
if __name__ == '__main__':
    cross_correlogram()
