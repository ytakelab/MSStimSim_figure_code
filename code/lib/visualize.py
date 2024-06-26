import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.size"] = 18
plt.rcParams["font.family"] = "Arial"
plt.rcParams['figure.subplot.bottom'] = 0.15


def visualize():
        """
        Visualize activity from .csv file.
        """
        
        tstart = 1000
        tstop = 2000

        ncells_p = 800
        ncells_b = 200
        ncells_o = 200
        ncells_ms_gaba = 15 
        ncells_ms_ach = 35
        ncells_ms_glu = 55
        ncells_ls = 30

        dt = 0.1

        tv = np.arange(tstop + dt, dt)

        ##### HPC ###################################################################

        HPC_spike = np.loadtxt(f'./tmp/spike/spike_HPC1.csv', delimiter=',')
        tvec, idvec = HPC_spike[0], HPC_spike[1]
        
        HPC_LFP = np.loadtxt(f'./tmp/LFP/LFP1.csv', delimiter=',')
        tvec_LFP, vs_LFP = HPC_LFP[0], HPC_LFP[1]
        
        
        spikes = [np.empty(0) for i in range(ncells_p + ncells_b + ncells_o)]
        for i in range(int(len(tvec))):
            j = int(idvec[i])
            spikes[j] = np.append(spikes[j], tvec[i])

        f, ax = plt.subplots(3, sharex = True)
        colors_p = [[1,0,0] for i in range(ncells_p)]
        colors_b = [[0,0,1] for i in range(ncells_b)]
        colors_o = [[0,1,0] for i in range(ncells_o)]
        colors_pbo = colors_p + colors_b + colors_o
        ax[0].eventplot(spikes, colors = colors_pbo)


        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_p_index = [i for i, x in enumerate(idvec) if 0 <= x <= 799]
        tvec_p = []
        for i in idvec_p_index:
            tvec_p.append(tvec[i])

        idvec_b_index = [i for i, x in enumerate(idvec) if 800 <= x <= 999]
        tvec_b = []
        for i in idvec_b_index:
            tvec_b.append(tvec[i])

        idvec_o_index = [i for i, x in enumerate(idvec) if 1000 <= x <= 1199]
        tvec_o = []
        for i in idvec_o_index:
            tvec_o.append(tvec[i])

        hg_p = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_p))):
            ix = int(tvec_p[i]/ tbin)
            hg_p[ix] = hg_p[ix] + 1

        hg_b = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_b))):
            ix = int(tvec_b[i]/ tbin)
            hg_b[ix] = hg_b[ix] + 1

        hg_o = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_o))):
            ix = int(tvec_o[i]/ tbin)
            hg_o[ix] = hg_o[ix] + 1



        ax[1].plot(ht, hg_p, color = "red", label = "PYR")
        ax[1].plot(ht, hg_b, color = "blue", label = "BAS")
        ax[1].plot(ht, hg_o, color = "green", label = "OLM")
        ax[1].set_ylim(0,30)


        ax[2].plot(tvec_LFP, vs_LFP, color = "black")
        ax[2].set_xlim(tstart,tstop)
        ax[2].set_ylim(0,2)



        ax[0].set_title("Raster", x = -0.1, y = 0.4)
        ax[1].set_title("Count",  x = -0.1, y = 0.4)
        ax[2].set_title("LFP",  x = -0.1, y = 0.4) 

        plt.suptitle("HPC activity", y = 0.915)
        #plt.xlabel("Time (ms)")
        #ax[1].legend(loc = 'upper right', bbox_to_anchor=(1.005, 2.56)) <--- when 12pt font
        ax[1].legend(loc = 'upper right', bbox_to_anchor=(1.005, 2.76))  # <--- when 18 pt font 

        for i in range(3):
            ax[i].spines['right'].set_visible(False)
            ax[i].spines['top'].set_visible(False)
            ax[i].spines['left'].set_visible(False)
            ax[i].spines['bottom'].set_visible(False)
            ax[i].axis("off")

        #ax[2].text(0.46, -0.05, "Time(ms)", verticalalignment='top', transform=ax[2].transAxes)

        plt.show()
        




        
        ######### MS #################################################################################################
        MS_spike = np.loadtxt(f'./tmp/spike/spike_MS1.csv', delimiter=',')
        tvec_ms, idvec_ms = MS_spike[0], MS_spike[1]

        spikes_ms = [np.empty(0) for i in range(ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu)]
        for i in range(int(len(tvec_ms))):
            j = int(idvec_ms[i])
            spikes_ms[j] = np.append(spikes_ms[j], tvec_ms[i])

        f, ax = plt.subplots(2, sharex = True)
        colors_gaba = [[0,1,0] for i in range(ncells_ms_gaba)]
        colors_ach = [[0,1,1] for i in range(ncells_ms_ach)]
        colors_glu = [[1,0,1] for i in range(ncells_ms_glu)]
        colors_ms = colors_gaba + colors_ach + colors_glu
        ax[0].eventplot(spikes_ms, colors = colors_ms)



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_gaba_index = [i for i, x in enumerate(idvec_ms) if 0 <= x <= ncells_ms_gaba - 1]
        tvec_gaba = []
        for i in idvec_gaba_index:
            tvec_gaba.append(tvec_ms[i])

        idvec_ach_index = [i for i, x in enumerate(idvec_ms) if ncells_ms_gaba <= x <= ncells_ms_gaba + ncells_ms_ach - 1]
        tvec_ach = []
        for i in idvec_ach_index:
            tvec_ach.append(tvec_ms[i])

        idvec_glu_index = [i for i, x in enumerate(idvec_ms) if ncells_ms_gaba + ncells_ms_ach <= x <= ncells_ms_gaba + ncells_ms_ach + ncells_ms_glu - 1]
        tvec_glu = []
        for i in idvec_glu_index:
            tvec_glu.append(tvec_ms[i])

        hg_gaba = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_gaba))):
            ix = int(tvec_gaba[i]/ tbin)
            hg_gaba[ix] = hg_gaba[ix] + 1

        hg_ach = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_ach))):
            ix = int(tvec_ach[i]/ tbin)
            hg_ach[ix] = hg_ach[ix] + 1

        hg_glu = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_glu))):
            ix = int(tvec_glu[i]/ tbin)
            hg_glu[ix] = hg_glu[ix] + 1

        ax[1].plot(ht, hg_gaba, color = [0, 1, 0], label = "GABA")
        ax[1].plot(ht, hg_ach, color = [0, 1, 1], label = "ACh")
        ax[1].plot(ht, hg_glu, color = [1, 0, 1], label = "Glu")


        ax[0].set_title("Raster", x = -0.1, y = 0.4)
        ax[1].set_title("Count",  x = -0.1, y = 0.4)

        plt.suptitle("MS activity", y = 0.915)
        #ax[1].legend(loc = 'upper right', bbox_to_anchor=(0.96, 2.4), fontsize = 12)
        ax[1].legend(loc = 'upper right', bbox_to_anchor=(0.96, 2.56))  # <--- when 18 pt font
        #plt.xlabel("Time (ms)")


        for i in range(2):
            ax[i].spines['right'].set_visible(False)
            ax[i].spines['top'].set_visible(False)
            ax[i].spines['left'].set_visible(False)
            ax[i].spines['bottom'].set_visible(False)
            ax[i].axis("off")

        #ax[1].text(0.46, -0.05, "Time(ms)", verticalalignment='top', transform=ax[1].transAxes)
        plt.show()




        ########### LS ######################################################################
        LS_spike = np.loadtxt(f'./tmp/spike/spike_LS1.csv', delimiter=',')
        tvec_ls, idvec_ls = LS_spike[0], LS_spike[1]

        spikes_ls = [np.empty(0) for i in range(ncells_ls)]
        for i in range(int(len(tvec_ls))):
            j = int(idvec_ls[i])
            spikes_ls[j] = np.append(spikes_ls[j], tvec_ls[i])

        f, ax = plt.subplots(2, sharex = True)
        colors_ls = [[0,0,0] for i in range(ncells_ls)]
        ax[0].eventplot(spikes_ls, colors = colors_ls)



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_ls_index = [i for i, x in enumerate(idvec_ls) if 0 <= x <= ncells_ls - 1]
        tvec_ls_gaba = []
        for i in idvec_ls_index:
            tvec_ls_gaba.append(tvec_ls[i])

        hg_ls = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_ls_gaba))):
            ix = int(tvec_ls_gaba[i]/ tbin)
            hg_ls[ix] = hg_ls[ix] + 1


        ax[1].plot(ht, hg_ls, color = "black")


        ax[0].set_title("Raster", x = -0.1, y = 0.4)
        ax[1].set_title("Count",  x = -0.1, y = 0.4)

        plt.suptitle("LS activity", y = 0.915)
        #plt.xlabel("Time (ms)")


        for i in range(2):
            ax[i].spines['right'].set_visible(False)
            ax[i].spines['top'].set_visible(False)
            ax[i].spines['left'].set_visible(False)
            ax[i].spines['bottom'].set_visible(False)
            ax[i].axis("off")

        #ax[1].text(0.46, -0.05, "Time(ms)", verticalalignment='top', transform=ax[1].transAxes)
        
        plt.show()







def visualize_CL():
        """
        Visualize activity including CL stim timing from .csv file.
        """
        
        threshold = 0.9  # mV
        
        tstart = 1000
        tstop = 2000

        ncells_p = 800
        ncells_b = 200
        ncells_o = 200
        ncells_ms_gaba = 15 
        ncells_ms_ach = 35
        ncells_ms_glu = 55
        ncells_ls = 30

        dt = 0.1

        tv = np.arange(tstop + dt, dt)

        ##### HPC ###################################################################

        HPC_spike = np.loadtxt(f'./tmp/spike/spike_HPC1.csv', delimiter=',')
        tvec, idvec = HPC_spike[0], HPC_spike[1]
        
        HPC_LFP = np.loadtxt(f'./tmp/LFP/LFP1.csv', delimiter=',')
        tvec_LFP, vs_LFP = HPC_LFP[0], HPC_LFP[1]
        
        
        spikes = [np.empty(0) for i in range(ncells_p + ncells_b + ncells_o)]
        for i in range(int(len(tvec))):
            j = int(idvec[i])
            spikes[j] = np.append(spikes[j], tvec[i])

        f, ax = plt.subplots(4, sharex = True)
        colors_p = [[1,0,0] for i in range(ncells_p)]
        colors_b = [[0,0,1] for i in range(ncells_b)]
        colors_o = [[0,1,0] for i in range(ncells_o)]
        colors_pbo = colors_p + colors_b + colors_o
        ax[0].eventplot(spikes, colors = colors_pbo)
        
        
        # CL stim trigger timing visulaize
        CL_timing = [0 for _ in range(len(tvec_LFP))]

        for i in range(len(vs_LFP) - 1):
            if vs_LFP[i] < threshold and vs_LFP[i + 1] >= threshold:   # when LFP beyond threshold from below to above 
                CL_timing[i] = 50
         
        ax[1].plot(tvec_LFP, CL_timing, color = "black")



        tbin = 0.2
        nbin = int((tstop / tbin)) + 1
        ht = np.linspace(0, tstop, nbin)

        idvec_p_index = [i for i, x in enumerate(idvec) if 0 <= x <= 799]
        tvec_p = []
        for i in idvec_p_index:
            tvec_p.append(tvec[i])

        idvec_b_index = [i for i, x in enumerate(idvec) if 800 <= x <= 999]
        tvec_b = []
        for i in idvec_b_index:
            tvec_b.append(tvec[i])

        idvec_o_index = [i for i, x in enumerate(idvec) if 1000 <= x <= 1199]
        tvec_o = []
        for i in idvec_o_index:
            tvec_o.append(tvec[i])

        hg_p = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_p))):
            ix = int(tvec_p[i]/ tbin)
            hg_p[ix] = hg_p[ix] + 1

        hg_b = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_b))):
            ix = int(tvec_b[i]/ tbin)
            hg_b[ix] = hg_b[ix] + 1

        hg_o = np.zeros(nbin, dtype = int)
        for i in range(int(len(tvec_o))):
            ix = int(tvec_o[i]/ tbin)
            hg_o[ix] = hg_o[ix] + 1



        ax[2].plot(ht, hg_p, color = "red", label = "PYR")
        ax[2].plot(ht, hg_b, color = "blue", label = "BAS")
        ax[2].plot(ht, hg_o, color = "green", label = "OLM")
        ax[2].set_ylim(0,30)


        ax[3].plot(tvec_LFP, vs_LFP)
        ax[3].plot(tvec_LFP, [threshold for _ in range(len(tvec_LFP))])  # threshold bar
        ax[3].set_xlim(tstart,tstop)
        ax[3].set_ylim(0,2)



        ax[0].set_title("Raster", x = -0.1, y = 0.4)
        ax[1].set_title("CL stim", x = -0.1, y = 0.4)
        ax[2].set_title("count",  x = -0.1, y = 0.4)
        ax[3].set_title("LFP\n(mV)",  x = -0.1, y = 0.4) 

        plt.suptitle("HPC activity", y = 0.915)
        plt.xlabel("Time (ms)")
        ax[2].legend(loc = 'upper right', bbox_to_anchor=(1.0, 3.5))


        for i in range(4):
            ax[i].spines['right'].set_visible(False)
            ax[i].spines['top'].set_visible(False)
            ax[i].spines['left'].set_visible(False)
            ax[i].spines['bottom'].set_visible(False)
            ax[i].axis("off")

        ax[3].text(0.46, -1.35, "Time(ms)", verticalalignment='top', transform=ax[2].transAxes)

        plt.show()

