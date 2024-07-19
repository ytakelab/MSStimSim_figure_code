import matplotlib.pyplot as plt
plt.rcParams['figure.subplot.bottom'] = 0.15
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 12

def FR():
    """ FR histogram n = 1. Simualtion was done at 1 trial(n = 1)."""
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
    tstart = 1000   # ms  # from this time, count spike.
    tstop = 2000    # ms  # this tstop means the tstop of main_work.py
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




    def spike_count(spike_id, ncells, filename):
    
        Hz = np.array([])   # x-axis firing rate of each cells

        spike_count_dict = Counter(spike_id)
        
        for cell_id in range(ncells):
        
            if cell_id in spike_count_dict:
                count = spike_count_dict[cell_id]
                hz = count / during
            else:  # did not spike
                hz = 0
        
            Hz = np.append(Hz, hz)
        
        

        bin = 1 # Hz # width of bar
        plt.hist(Hz, bins = np.arange(min(Hz), max(Hz) + bin, bin), color = "black")
        plt.xlabel("Firing (Hz)")
        plt.ylabel("count")
        plt.title(f"{filename} n = 1")
        plt.tick_params(labelsize = 12)  # font size of tick
        
        
        plt.gca().spines['right'].set_visible(False)
        plt.gca().spines['top'].set_visible(False)
        

        plt.savefig(f"./tmp/firingrate/{filename}.png", facecolor = "white", edgecolor = "coral")
        plt.savefig(f"./tmp/firingrate/{filename}.svg", facecolor = "white", edgecolor = "coral")
        plt.close()



    for spike_id, ncells, filename in zip([HPC_PYR_id, HPC_BAS_id, HPC_OLM_id, MS_GABA_id, MS_ACh_id, MS_Glu_id, LS_GABA_id],
                                          [hpc_pyr, hpc_bas, hpc_olm, ms_gaba, ms_ach, ms_glu, ls_gaba],
                                          ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
        spike_count(spike_id, ncells, filename)
















def FR_stim():
	""" Bar graph title is HPC_PYR or HPC_BAS or HPC_OLM or MS_GABA or MS_Glu or MS_ACh or LS_GABA (stim).
	    x-axis is stim pattern (Glu, GABA, ACh) = (+, -, +) etc ... """
	
	loop = 400  # basic 400 , n = 50 * 8 stim pattern

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	firing_id_HPC_PYR = [[] for i in range(8)]
	firing_id_HPC_BAS = [[] for i in range(8)]
	firing_id_HPC_OLM = [[] for i in range(8)]
	
	firing_id_MS_GABA = [[] for i in range(8)]
	firing_id_MS_Glu = [[] for i in range(8)]
	firing_id_MS_ACh = [[] for i in range(8)]
	
	firing_id_LS_GABA = [[] for i in range(8)]

	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200
	
	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55
	
	ls_gaba = 30

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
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



		# save spike_id in list of each activation(stimulation) pattern
			
		"""
		(Glu, GABA, ACh) = ( , , ) stim pattern
		1.csv (-, -, -)  2.csv (-, +, -)  3.csv (-, -, +)  4.csv (-, +, +)  5.csv (+, -, -)  6.csv (+, +, -)  7.csv (+, -, +)  8.csv (+, +, +) ......
		"""
		for i in HPC_PYR_id:
			firing_id_HPC_PYR[(sim_id - 1) % 8].append(i)
		for i in HPC_BAS_id:
			firing_id_HPC_BAS[(sim_id - 1) % 8].append(i)
		for i in HPC_OLM_id:
			firing_id_HPC_OLM[(sim_id - 1) % 8].append(i)

		for i in MS_GABA_id:
			firing_id_MS_GABA[(sim_id - 1) % 8].append(i)
		for i in MS_Glu_id:
			firing_id_MS_Glu[(sim_id - 1) % 8].append(i)
		for i in MS_ACh_id:
			firing_id_MS_ACh[(sim_id - 1) % 8].append(i)
		
		for i in LS_GABA_id:
			firing_id_LS_GABA[(sim_id - 1) % 8].append(i)


	def cumsum(nums):    
	    tmp_sum = 0
	    cum_sum = [0]

	    for i in nums:
	        tmp_sum += i
	        cum_sum.append(tmp_sum)

	    return cum_sum


	def Box(spike_id, filename, StimType):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		cum_Hz_list = [] # cumsum count of Hz (in each activation(stimulation) pattern) 
		
		for i in range(8):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/(loop//8)) / during  # divide id_count by (loop//8) means average
			    Hz = np.append(Hz, hz)
			Hz_list.append(Hz)
			
			bin = 1 # Hz # width of bar
			count_Hz = plt.hist(Hz, bins = [i for i in np.arange(min(Hz), max(Hz) + bin, bin)])
			plt.close()
			cum_Hz = np.array(cumsum(count_Hz[0]))
			cum_Hz_list.append(cum_Hz)
		
		
		
		# Mann-Whitney U Test (Box graph) 
		p_value_mwu = []
		u_value_mwu = []
		free = []  # degree of freedom
		
		for i in range(1, 8):
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
			u_value_mwu.append(mwu_value[0])
			free.append(len(Hz_list[0]) + len(Hz_list[i]) - 2)
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value, u-value, degree of freedom
		with open(f"./tmp/firingrate/{filename}_MWU_p_u_free.csv", "w", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
			csv.writer(f).writerow(u_value_mwu)
			csv.writer(f).writerow(free)
			
			
		# prepare * mark according to p-value(MW-U test)
		mark_mwu = [""]
		for p in p_mwu_bon:
			if p <= 0.001:
				mark_mwu.append("***")
			elif p <= 0.01:
				mark_mwu.append("**")
			elif p <= 0.05:
				mark_mwu.append("*")
			else:
				mark_mwu.append("") 
		
		
		
		# depict Box graph
		fig, ax = plt.subplots()
		colors = ["white", "gray","gray","gray","gray","gray","gray","gray"]
		bp = ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4],Hz_list[5],Hz_list[6],Hz_list[7]), sym = "", patch_artist = True, medianprops = dict(color = 'black', linewidth=1))

		for b, c in zip(bp['boxes'], colors):
		    b.set(color='black', linewidth=1)
		    b.set_facecolor(c)
		
		loc_x_list = [0.075, 0.183, 0.305, 0.43, 0.555, 0.68, 0.805, 0.93]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["-\n-\n-", "-\n+\n-", "-\n-\n+", "-\n+\n+", "+\n-\n-", "+\n+\n-", "+\n-\n+", "+\n+\n+"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		plt.ylabel("firing rate(Hz)")
		title_name = filename.replace("_", " ")
		plt.title(f"{title_name} {StimType}")
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		#plt.show()
		plt.savefig(f"./tmp/firingrate/Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/firingrate/Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		
		Median = []
		Q75 = []
		Q25 = []
		IQR = []
		
		for i in range(8):
			q75, q50, q25 = np.percentile(Hz_list[i], [75 ,50, 25])
			iqr = q75 - q25
			
			Median.append(q50)
			Q75.append(q75)
			Q25.append(q25)
			IQR.append(iqr)
		
		with open(f"./tmp/firingrate/{filename}_MedianQ75Q25IQR.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)

		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM, firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu, firing_id_LS_GABA], 
	                              ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
	    Box(spike_id, filename, "Closed loop")
















def FR_stim_5pattern():
	""" Bar graph title is HPC_PYR or HPC_BAS or HPC_OLM or MS_GABA or MS_Glu or MS_ACh or LS_GABA (stim).
	    x-axis is stim pattern (Glu, GABA, ACh) = (-, -, -) etc ...  only 5 stim pattern for paper figure."""
	
	loop = 400  # basic 400 , n = 50 * 8 stim pattern

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	firing_id_HPC_PYR = [[] for i in range(5)]
	firing_id_HPC_BAS = [[] for i in range(5)]
	firing_id_HPC_OLM = [[] for i in range(5)]
	
	firing_id_MS_GABA = [[] for i in range(5)]
	firing_id_MS_Glu = [[] for i in range(5)]
	firing_id_MS_ACh = [[] for i in range(5)]
	
	firing_id_LS_GABA = [[] for i in range(5)]

	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200
	
	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55
	
	ls_gaba = 30

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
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



		# save spike_id in list of each activation(stimulation) pattern
			
		"""
		(Glu, GABA, ACh) = ( , , ) stim pattern
		1.csv (-, -, -)  2.csv (-, +, -)  3.csv (-, -, +)  4.csv (-, +, +)  5.csv (+, -, -)  6.csv (+, +, -)  7.csv (+, -, +)  8.csv (+, +, +) ......
		
		this time bar graph x-axis is (---, +--, -+-, --+, +++).
		
		"""
		
		if sim_id % 8 == 1:  # ---
			index = 0
		elif sim_id % 8 == 5:  # +--
			index = 1
		elif sim_id % 8 == 2:  # -+-
			index = 2
		elif sim_id % 8 == 3:  # --+
			index = 3
		elif sim_id % 8 == 0:  # +++
			index = 4
		else:
			continue

		
		for i in HPC_PYR_id:
			firing_id_HPC_PYR[index].append(i)
		for i in HPC_BAS_id:
			firing_id_HPC_BAS[index].append(i)
		for i in HPC_OLM_id:
			firing_id_HPC_OLM[index].append(i)

		for i in MS_GABA_id:
			firing_id_MS_GABA[index].append(i)
		for i in MS_Glu_id:
			firing_id_MS_Glu[index].append(i)
		for i in MS_ACh_id:
			firing_id_MS_ACh[index].append(i)
		
		for i in LS_GABA_id:
			firing_id_LS_GABA[index].append(i)


	def cumsum(nums):    
	    tmp_sum = 0
	    cum_sum = [0]

	    for i in nums:
	        tmp_sum += i
	        cum_sum.append(tmp_sum)

	    return cum_sum


	def Box(spike_id, filename, StimType):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		cum_Hz_list = [] # cumsum count of Hz (in each activation(stimulation) pattern) 
		
		for i in range(5):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/(loop//8)) / during  # divide id_count by (loop//8) means average
			    Hz = np.append(Hz, hz)
			Hz_list.append(Hz)
			
			bin = 1 # Hz # width of bar
			count_Hz = plt.hist(Hz, bins = [i for i in np.arange(min(Hz), max(Hz) + bin, bin)])
			plt.close()
			cum_Hz = np.array(cumsum(count_Hz[0]))
			cum_Hz_list.append(cum_Hz)
		
		
		
		# Mann-Whitney U Test (Box graph) 
		p_value_mwu = []
		u_value_mwu = []
		free = []  # degree of freedom
		
		for i in range(1, 5):
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
			u_value_mwu.append(mwu_value[0])
			free.append(len(Hz_list[0]) + len(Hz_list[i]) - 2)
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value, u-value, degree of freedom
		with open(f"./tmp/firingrate/{filename}_MWU_p_u_free.csv", "w", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
			csv.writer(f).writerow(u_value_mwu)
			csv.writer(f).writerow(free)
			
			
		# prepare * mark according to p-value(MW-U test)
		mark_mwu = [""]
		for p in p_mwu_bon:
			if p <= 0.001:
				mark_mwu.append("***")
			elif p <= 0.01:
				mark_mwu.append("**")
			elif p <= 0.05:
				mark_mwu.append("*")
			else:
				mark_mwu.append("") 
		
		
		
		# depict Box graph
		fig, ax = plt.subplots()
		colors = ["white", "gray","gray","gray","gray"]
		bp = ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4]), sym = "", patch_artist = True, medianprops = dict(color = 'black', linewidth=1))

		for b, c in zip(bp['boxes'], colors):
		    b.set(color='black', linewidth=1)
		    b.set_facecolor(c)
		
		loc_x_list = [0, 0.3, 0.49, 0.7, 0.89]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["-\n-\n-", "+\n-\n-", "-\n+\n-", "-\n-\n+", "+\n+\n+"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		plt.ylabel("Firing rate (Hz)")
		title_name = filename.replace("_", " ")
		plt.title(f"{StimType}")
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		#plt.show()
		plt.savefig(f"./tmp/firingrate/Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/firingrate/Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		
		Median = []
		Q75 = []
		Q25 = []
		IQR = []
		
		for i in range(5):
			q75, q50, q25 = np.percentile(Hz_list[i], [75 ,50, 25])
			iqr = q75 - q25
			
			Median.append(q50)
			Q75.append(q75)
			Q25.append(q25)
			IQR.append(iqr)
		
		with open(f"./tmp/firingrate/{filename}_MedianQ75Q25IQR.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)

		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM, firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu, firing_id_LS_GABA], 
	                              ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
	    Box(spike_id, filename, "Closed-loop")








def FR_withoutProj():
	""" Bar graph title is HPC_PYR or HPC_BAS or HPC_OLM or MS_GABA or MS_Glu or MS_ACh or LS_GABA.
	    x-axis is projection pattern (Glu, GABA, ACh) = (+, -, +) etc ... """
	
	loop = 400  # basic 400 , n = 50 * 8 proj pattern

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	firing_id_HPC_PYR = [[] for i in range(8)]
	firing_id_HPC_BAS = [[] for i in range(8)]
	firing_id_HPC_OLM = [[] for i in range(8)]
	
	firing_id_MS_GABA = [[] for i in range(8)]
	firing_id_MS_Glu = [[] for i in range(8)]
	firing_id_MS_ACh = [[] for i in range(8)]
	
	firing_id_LS_GABA = [[] for i in range(8)]

	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200
	
	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55
	
	ls_gaba = 30

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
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



		# save spike_id in list of each projection pattern
			
		"""
		(Glu, GABA, ACh) = ( , , ) proj pattern
		LFP1.csv (+, +, +)  LFP2.csv (+, -, +)  LFP3.csv (+, +, -)  LFP4.csv (+, -, -)  LFP5.csv (-, +, +)  LFP6.csv (-, -, +)  LFP7.csv (-, +, -)  LFP8.csv (-, -, -) ......
		"""
		for i in HPC_PYR_id:
			firing_id_HPC_PYR[(sim_id - 1) % 8].append(i)
		for i in HPC_BAS_id:
			firing_id_HPC_BAS[(sim_id - 1) % 8].append(i)
		for i in HPC_OLM_id:
			firing_id_HPC_OLM[(sim_id - 1) % 8].append(i)

		for i in MS_GABA_id:
			firing_id_MS_GABA[(sim_id - 1) % 8].append(i)
		for i in MS_Glu_id:
			firing_id_MS_Glu[(sim_id - 1) % 8].append(i)
		for i in MS_ACh_id:
			firing_id_MS_ACh[(sim_id - 1) % 8].append(i)
		
		for i in LS_GABA_id:
			firing_id_LS_GABA[(sim_id - 1) % 8].append(i)


	def cumsum(nums):    
	    tmp_sum = 0
	    cum_sum = [0]

	    for i in nums:
	        tmp_sum += i
	        cum_sum.append(tmp_sum)

	    return cum_sum


	def Box(spike_id, filename):
		Hz_list = []     # Hz in each projection pattern
		cum_Hz_list = [] # cumsum count of Hz (in each projection pattern) 
		
		for i in range(8):
			Hz = np.array([]) # Hz in the projection pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/(loop//8)) / during  # divide id_count by (loop//8) means average
			    Hz = np.append(Hz, hz)
			Hz_list.append(Hz)
			
			bin = 1 # Hz # width of bar
			count_Hz = plt.hist(Hz, bins = [i for i in np.arange(min(Hz), max(Hz) + bin, bin)])
			plt.close()
			cum_Hz = np.array(cumsum(count_Hz[0]))
			cum_Hz_list.append(cum_Hz)
		
		
		
		# Mann-Whitney U Test (Box graph) 
		p_value_mwu = []
		u_value_mwu = []
		free = []  # degree of freedom
		
		for i in range(1, 8):
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
			u_value_mwu.append(mwu_value[0])
			free.append(len(Hz_list[0]) + len(Hz_list[i]) - 2)
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value, u-value, degree of freedom
		with open(f"./tmp/firingrate/{filename}_MWU_p_u_free.csv", "w", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
			csv.writer(f).writerow(u_value_mwu)
			csv.writer(f).writerow(free)
			
			
		# prepare * mark according to p-value(MW-U test)
		mark_mwu = [""]
		for p in p_mwu_bon:
			if p <= 0.001:
				mark_mwu.append("***")
			elif p <= 0.01:
				mark_mwu.append("**")
			elif p <= 0.05:
				mark_mwu.append("*")
			else:
				mark_mwu.append("") 
		
		
		
		# depict Box graph
		fig, ax = plt.subplots()
		colors = ["white", "gray","gray","gray","gray","gray","gray","gray"]
		bp = ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4],Hz_list[5],Hz_list[6],Hz_list[7]), sym = "", patch_artist = True, medianprops = dict(color = 'black', linewidth=1))

		for b, c in zip(bp['boxes'], colors):
		    b.set(color='black', linewidth=1)
		    b.set_facecolor(c)
		
		loc_x_list = [0.075, 0.183, 0.305, 0.43, 0.555, 0.68, 0.805, 0.93]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["+\n+\n+", "+\n-\n+", "+\n+\n-", "+\n-\n-", "-\n+\n+", "-\n-\n+", "-\n+\n-", "-\n-\n-"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		plt.ylabel("firing rate(Hz)")
		title_name = filename.replace("_", " ")
		plt.title(f"{title_name}")
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		#plt.show()
		plt.savefig(f"./tmp/firingrate/Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/firingrate/Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		
		Median = []
		Q75 = []
		Q25 = []
		IQR = []
		
		for i in range(8):
			q75, q50, q25 = np.percentile(Hz_list[i], [75 ,50, 25])
			iqr = q75 - q25
			
			Median.append(q50)
			Q75.append(q75)
			Q25.append(q25)
			IQR.append(iqr)
		
		with open(f"./tmp/firingrate/{filename}_MedianQ75Q25IQR.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)

		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM, firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu, firing_id_LS_GABA], 
	                              ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
	    Box(spike_id, filename)








def FR_VariousDelay():
	""" CLoff, 10ms, 20ms, 30ms, ... 70ms """

	loop = 50  # This is trial n of each delay pattern.

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests
	
	firing_id_HPC_PYR = [[] for i in range(8)]
	firing_id_HPC_BAS = [[] for i in range(8)]
	firing_id_HPC_OLM = [[] for i in range(8)]
	
	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s


	# CL stim +++ (delay 10ms - 70ms)
	for sim_id in range(1, loop + 1):
		
		for delay in range(10, 80, 10):
			# load spike data
			spike_HPC = np.loadtxt(f"./tmp/spike/CLdelay{delay}/spike_HPC{sim_id}.csv", delimiter = ",")

			# In each area, get spike id
			spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
			HPC_PYR_id = spike_HPC_PYR[1]

			spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
			HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

			spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
			HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas
			
			for i in HPC_PYR_id:
				firing_id_HPC_PYR[delay // 10].append(i)
			for i in HPC_BAS_id:
				firing_id_HPC_BAS[delay // 10].append(i)
			for i in HPC_OLM_id:
				firing_id_HPC_OLM[delay // 10].append(i)

	# CL off (---)
	for sim_id in range(1, loop + 1):
		
		# load spike data
		spike_HPC = np.loadtxt(f"./tmp/spike/CLoff/spike_HPC{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
		spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
		HPC_PYR_id = spike_HPC_PYR[1]

		spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
		HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

		spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
		HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas
		
		for i in HPC_PYR_id:
			firing_id_HPC_PYR[0].append(i)
		for i in HPC_BAS_id:
			firing_id_HPC_BAS[0].append(i)
		for i in HPC_OLM_id:
			firing_id_HPC_OLM[0].append(i)
		


	def Box(spike_id, filename):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		
		for i in range(8):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/loop) / during  # divide id_count by loop(n of each delay pattern) means average
			    Hz = np.append(Hz, hz)
			Hz_list.append(Hz)
					
		
		# Mann-Whitney U Test (Box graph) 
		p_value_mwu = []
		u_value_mwu = []
		free = []  # degree of freedom
		
		for i in range(1, 8):
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
			u_value_mwu.append(mwu_value[0])
			free.append(len(Hz_list[0]) + len(Hz_list[i]) - 2)
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value, u-value, degree of freedom
		with open(f"./tmp/firingrate/CL_variousDelay_{filename}_MWU.csv", "w", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
			csv.writer(f).writerow(u_value_mwu)
			csv.writer(f).writerow(free)
		
		
		# prepare * mark according to p-value(MW-U test)
		mark_mwu = [""]
		for p in p_mwu_bon:
			if p <= 0.001:
				mark_mwu.append("***")
			elif p <= 0.01:
				mark_mwu.append("**")
			elif p <= 0.05:
				mark_mwu.append("*")
			else:
				mark_mwu.append("") 
		
		# depict Box graph
		fig, ax = plt.subplots()
		colors = ["white", "gray", "gray","gray","gray","gray","gray","gray"]
		bp = ax.boxplot((Hz_list[0], Hz_list[1], Hz_list[2], Hz_list[3], Hz_list[4], Hz_list[5], Hz_list[6], Hz_list[7]), sym = "", patch_artist = True, medianprops = dict(color = 'black', linewidth=1))

		for b, c in zip(bp['boxes'], colors):
		    b.set(color='black', linewidth=1)
		    b.set_facecolor(c)
		
		loc_x_list = [0.075, 0.183, 0.305, 0.43, 0.555, 0.68, 0.805, 0.93]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["OFF\n---", "10\n+++", "20\n+++", "30\n+++\n delay (ms)", "40\n+++", "50\n+++", "60\n+++", "70\n+++"])
		plt.ylabel("firing rate(Hz)")
		plt.title(f"Closed-loop")

		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)

		#plt.show()
		plt.savefig(f"./tmp/firingrate/CL_variousDelay_Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/firingrate/CL_variousDelay_Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		Median = []
		Q75 = []
		Q25 = []
		IQR = []
		
		for i in range(8):
			q75, q50, q25 = np.percentile(Hz_list[i], [75 ,50, 25])
			iqr = q75 - q25
			
			Median.append(q50)
			Q75.append(q75)
			Q25.append(q25)
			IQR.append(iqr)
		
		with open(f"./tmp/firingrate/CL_variousDelay_{filename}_MedianQ75Q25IQR.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)
		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM], ["HPC_PYR", "HPC_BAS", "HPC_OLM"]):
	    Box(spike_id, filename)

















def FR_VariousDelay_0_20_40_60():
	""" CLoff, 0ms, 20ms, 40ms, 60ms """

	loop = 50  # This is trial n of each delay pattern.

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests
	
	firing_id_HPC_PYR = [[] for i in range(5)]
	firing_id_HPC_BAS = [[] for i in range(5)]
	firing_id_HPC_OLM = [[] for i in range(5)]
	
	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s


	# CL stim +++ (delay 0ms, 20ms, 40ms, 60ms)
	for sim_id in range(1, loop + 1):
		
		for delay in range(0, 80, 20):
			# load spike data
			spike_HPC = np.loadtxt(f"./tmp/spike/CLdelay{delay}/spike_HPC{sim_id}.csv", delimiter = ",")

			# In each area, get spike id
			spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
			HPC_PYR_id = spike_HPC_PYR[1]

			spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
			HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

			spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
			HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas
			
			if delay == 0:
				index = 1
			elif delay == 20:
				index = 2
			elif delay == 40:
				index = 3
			elif delay == 60:
				index = 4
			
			for i in HPC_PYR_id:
				firing_id_HPC_PYR[index].append(i)
			for i in HPC_BAS_id:
				firing_id_HPC_BAS[index].append(i)
			for i in HPC_OLM_id:
				firing_id_HPC_OLM[index].append(i)

	# CL off (---)
	for sim_id in range(1, loop + 1):
		
		# load spike data
		spike_HPC = np.loadtxt(f"./tmp/spike/CLoff/spike_HPC{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
		spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
		HPC_PYR_id = spike_HPC_PYR[1]

		spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
		HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

		spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
		HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas
		
		for i in HPC_PYR_id:
			firing_id_HPC_PYR[0].append(i)
		for i in HPC_BAS_id:
			firing_id_HPC_BAS[0].append(i)
		for i in HPC_OLM_id:
			firing_id_HPC_OLM[0].append(i)
			


	def Box(spike_id, filename):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		
		for i in range(5):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/loop) / during  # divide id_count by loop(n of each delay pattern) means average
			    Hz = np.append(Hz, hz)
			Hz_list.append(Hz)
					
		
		# Mann-Whitney U Test (Box graph) 
		p_value_mwu = []
		u_value_mwu = []
		free = []  # degree of freedom
		
		for i in range(1, 5):
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
			u_value_mwu.append(mwu_value[0])
			free.append(len(Hz_list[0]) + len(Hz_list[i]) - 2)
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value, u-value, degree of freedom
		with open(f"./tmp/firingrate/CL_variousDelay_{filename}_MWU.csv", "w", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
			csv.writer(f).writerow(u_value_mwu)
			csv.writer(f).writerow(free)
		
		
		# prepare * mark according to p-value(MW-U test)
		mark_mwu = [""]
		for p in p_mwu_bon:
			if p <= 0.001:
				mark_mwu.append("***")
			elif p <= 0.01:
				mark_mwu.append("**")
			elif p <= 0.05:
				mark_mwu.append("*")
			else:
				mark_mwu.append("") 
		
		# depict Box graph
		fig, ax = plt.subplots()
		colors = ["white", "gray", "gray","gray","gray"]
		bp = ax.boxplot((Hz_list[0], Hz_list[1], Hz_list[2], Hz_list[3], Hz_list[4]), sym = "", patch_artist = True, medianprops = dict(color = 'black', linewidth=1))

		for b, c in zip(bp['boxes'], colors):
		    b.set(color='black', linewidth=1)
		    b.set_facecolor(c)
		
		loc_x_list = [0, 0.3, 0.49, 0.7, 0.89]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["OFF\n---", "0\n+++", "20\n+++\n Delay (ms)", "40\n+++", "60\n+++"])
		plt.ylabel("Firing rate (Hz)")
		plt.title(f"Closed-loop")
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)

		#plt.show()
		plt.savefig(f"./tmp/firingrate/CL_variousDelay_Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./tmp/firingrate/CL_variousDelay_Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		Median = []
		Q75 = []
		Q25 = []
		IQR = []
		
		for i in range(5):
			q75, q50, q25 = np.percentile(Hz_list[i], [75 ,50, 25])
			iqr = q75 - q25
			
			Median.append(q50)
			Q75.append(q75)
			Q25.append(q25)
			IQR.append(iqr)
		
		with open(f"./tmp/firingrate/CL_variousDelay_{filename}_MedianQ75Q25IQR.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)
		


        # 箱ひげ図の作図に必要なだけの5パターンの各データ をcsvに書き出す。
		data = [Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4]]
		with open(f"figS7_{filename[4:]}_CL.csv", 'w', newline='') as csvfile:
			csvwriter = csv.writer(csvfile)
			for row in data:
				csvwriter.writerow(row)




	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM], ["HPC_PYR", "HPC_BAS", "HPC_OLM"]):
	    Box(spike_id, filename)
