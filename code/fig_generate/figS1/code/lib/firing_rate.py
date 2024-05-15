import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 18
plt.rcParams['figure.subplot.bottom'] = 0.15

def FR():
    import numpy as np
    import matplotlib.pyplot as plt
    from collections import Counter

    #********************
    sim_id = 1
    #********************

    hpc_pyr = 800
    hpc_bas = 200
    hpc_olm = 200
    ms_gaba = 15
    ms_ach = 35
    ms_glu = 55
    ls_gaba = 30

    spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
    spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
    spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")



    #************************************************************
    tstart = 200    # ms  # from this time, count spike.
    tstop = 1200    # ms  # this tstop means the tstop of main_work.py
    #************************************************************
    during = (tstop - tstart) / 1000   # s


    spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
    HPC_PYR_id = spike_HPC_PYR[1]

    spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
    HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

    spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
    HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas

    spike_MS_GABA = spike_MS[:, (spike_MS[1] <= ms_gaba - 1) & (tstart <= spike_MS[0])]
    MS_GABA_id = spike_MS_GABA[1]

    spike_MS_ACh = spike_MS[:, (ms_gaba <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach - 1) & (tstart <= spike_MS[0])]
    MS_ACh_id = spike_MS_ACh[1] - ms_gaba

    spike_MS_Glu = spike_MS[:, (ms_gaba + ms_ach <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach  + ms_glu - 1) & (tstart <= spike_MS[0])]
    MS_Glu_id = spike_MS_Glu[1] - ms_gaba - ms_ach

    spike_LS_GABA = spike_LS[:, (spike_LS[1] <= ls_gaba - 1) & (tstart <= spike_LS[0])]
    LS_GABA_id = spike_LS_GABA[1]




    def spike_count(spike_id, filename):
        Hz = np.array([])   # x-axis firing rate of each cells

        spike_count_dict = Counter(spike_id)
        for count in spike_count_dict.values():
            hz = count / during
            Hz = np.append(Hz, hz)


        bin = 1 # Hz # width of bar
        plt.hist(Hz, bins = [i for i in np.arange(min(Hz), max(Hz) + bin, bin)], color = "black")
        plt.xlabel("Firing (Hz)")
        plt.ylabel("count")
        plt.title(f"{filename}")
        
        
        plt.gca().spines['right'].set_visible(False)
        plt.gca().spines['top'].set_visible(False)
        

        plt.savefig(f"./tmp/firingrate/{filename}.png", facecolor = "white", edgecolor = "coral")
        plt.savefig(f"./tmp/firingrate/{filename}.svg", facecolor = "white", edgecolor = "coral")
        plt.close()



    for spike_id, filename in zip([HPC_PYR_id, HPC_BAS_id, HPC_OLM_id, MS_GABA_id, MS_ACh_id, MS_Glu_id, LS_GABA_id], ["HPC-PYR", "HPC-BAS", "HPC-OLM", "MS-GABA", "MS-ACh", "MS-Glu", "LS-GABA"]):
        spike_count(spike_id, filename)




if __name__ == "__main__":
    FR()
