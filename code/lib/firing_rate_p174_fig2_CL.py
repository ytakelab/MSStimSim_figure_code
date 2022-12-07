import pdb

def FR():

	loop = 400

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
	closed_delay = 10 # ms
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_HPC = np.loadtxt(f"./{closed_delay}/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		spike_MS = np.loadtxt(f"./{closed_delay}/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		spike_LS = np.loadtxt(f"./{closed_delay}/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")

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

		if sim_id % 8 == 1:  # +++
			index = 4
		elif sim_id % 8 == 4:  # +--
			index = 1
		elif sim_id % 8 == 6:  # --+
			index = 3
		elif sim_id % 8 == 7:  # -+-
			index = 2
		elif sim_id % 8 == 0:  # ---
			index = 0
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


	def CC_Box(spike_id, filename):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		cum_Hz_list = [] # cumsum count of Hz (in each activation(stimulation) pattern) 
		
		for i in range(5):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/(loop//8)) / during  # divide id_count by (loop//8) means average
			    Hz = np.append(Hz, hz)
			if len(Hz) == 0:
				Hz = np.array([0])
			Hz_list.append(Hz)
			
			bin = 1 # Hz # width of bar
			count_Hz = plt.hist(Hz, bins = [i for i in np.arange(min(Hz), max(Hz) + bin, bin)])
			plt.close()
			cum_Hz = np.array(cumsum(count_Hz[0]))
			cum_Hz_list.append(cum_Hz)
		
		
		
		# Check values of variable before Test
		#pdb.set_trace()
		
		
		
		# Kolmogorov-Smirnov Test(Cumulative Curve) , and  Mann-Whitney U Test (Box graph) 
		p_value_ks = []
		p_value_mwu = []
		
		for i in range(1, 5):
			ks_value = stats.ks_2samp(Hz_list[0], Hz_list[i])
			p_value_ks.append(ks_value[1])
			
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_ks_bon = bonferroni(p_value_ks)
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value
		with open(f"./{closed_delay}/firingrate/fig2_CL_{filename}_KS.csv", "a", newline = "") as f:
			csv.writer(f).writerow(p_ks_bon)
		with open(f"./{closed_delay}/firingrate/fig2_CL_{filename}_MWU.csv", "a", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
		
		# prepare * mark according to p-value(KS test)
		mark_ks = [""]
		for p in p_ks_bon:
			if p <= 0.001:
				mark_ks.append("***")
			elif p <= 0.01:
				mark_ks.append("**")
			elif p <= 0.05:
				mark_ks.append("*")
			else:
				mark_ks.append("") 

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
		
		
		
		"""
		# depict Cumulative Curve
		fig, ax = plt.subplots()
		for c, pattern, mark in zip(cum_Hz_list, ["000","010","001","011","100","110","101","111"], mark_ks):
			plt.plot(c, label = f"{pattern}  {mark}")
		plt.xlabel("Firing rate(Hz)")
		plt.ylabel("cumsum_count")
		plt.title(f"Firing rate Cumulative Curve  ({filename}) n = {loop//8} closed_delay = {closed_delay}ms ")
		plt.legend()
		#plt.show()
		plt.savefig(f"./tmp/firingrate/{filename}_CC.png", facecolor = "azure", edgecolor = "coral")
		"""
		
		# depict Box graph
		fig, ax = plt.subplots()
		ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4],), sym = "")
		
		loc_x_list = [0, 0.3, 0.49, 0.7, 0.89]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["-\n-\n-", "+\n-\n-", "-\n+\n-", "-\n-\n+", "+\n+\n+"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		plt.ylabel("firing rate(Hz)")
		plt.title(f"Firing rate BoxPlot ({filename}) n = {loop//8} closed_delay = {closed_delay}ms")
		#plt.show()
		plt.savefig(f"./{closed_delay}/firingrate/fig2_CL_Box_{filename}.png", facecolor = "azure", edgecolor = "coral")
		
		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM, firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu, firing_id_LS_GABA], ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
	    CC_Box(spike_id, filename)










def FR_delay():
	loop = 800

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

		# save spike_id in list of each delay pattern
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


	def CC_Box(spike_id, filename):
		Hz_list = []     # Hz in each delay pattern
		cum_Hz_list = [] # cumsum count of Hz (in each delay pattern) 
		
		for i in range(8):
			Hz = np.array([]) # Hz in the delay pattern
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
		
		
		
		# Check values of variable before Test
		#pdb.set_trace()
		
		
		
		# Kolmogorov-Smirnov Test(Cumulative Curve) , and  Mann-Whitney U Test (Box graph) 
		p_value_ks = []
		p_value_mwu = []
		
		for i in range(1, 8):
			ks_value = stats.ks_2samp(Hz_list[0], Hz_list[i])
			p_value_ks.append(ks_value[1])
			
			mwu_value = stats.mannwhitneyu(Hz_list[0], Hz_list[i], alternative='two-sided')
			p_value_mwu.append(mwu_value[1])
		
		# Bonferroni Test
		def bonferroni(p_value_list):
			result = multipletests(p_value_list, method = "bonferroni")
			return result[1]  # this is np.array consisted of p-value(after bonferroni)
		
		p_ks_bon = bonferroni(p_value_ks)
		p_mwu_bon = bonferroni(p_value_mwu)
		
		# save p-value
		with open(f"./tmp/firingrate/delay_{filename}_KS.csv", "a", newline = "") as f:
			csv.writer(f).writerow(p_ks_bon)
		with open(f"./tmp/firingrate/delay_{filename}_MWU.csv", "a", newline = "") as f:
			csv.writer(f).writerow(p_mwu_bon)
		
		# prepare * mark according to p-value(KS test)
		mark_ks = [""]
		for p in p_ks_bon:
			if p <= 0.001:
				mark_ks.append("***")
			elif p <= 0.01:
				mark_ks.append("**")
			elif p <= 0.05:
				mark_ks.append("*")
			else:
				mark_ks.append("") 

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
		
		
		
		
		# depict Cumulative Curve
		fig, ax = plt.subplots()
		for c, pattern, mark in zip(cum_Hz_list, ["0ms","10ms","20ms","30ms","40ms","50ms","60ms","70ms"], mark_ks):
			plt.plot(c, label = f"{pattern}  {mark}")
		plt.xlabel("Firing rate(Hz)")
		plt.ylabel("cumsum_count")
		plt.title(f"Firing rate Cumulative Curve  ({filename}) n = {loop//8}")
		plt.legend()
		#plt.show()
		plt.savefig(f"./tmp/firingrate/delay_{filename}_CC.png", facecolor = "azure", edgecolor = "coral")
		
		
		# depict Box graph
		fig, ax = plt.subplots()
		ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4],Hz_list[5],Hz_list[6],Hz_list[7]), sym = "")
		
		loc_x_list = [0.075, 0.183, 0.305, 0.43, 0.555, 0.68, 0.805, 0.93]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels([0, 10, 20, 30, 40, 50, 60, 70])
		plt.xlabel("closed delay(ms)")
		plt.ylabel("firing rate(Hz)")
		plt.title(f"Firing rate BoxPlot ({filename}) n = {loop//8}")
		#plt.show()
		plt.savefig(f"./tmp/firingrate/delay_Box_{filename}.png", facecolor = "azure", edgecolor = "coral")
		
		





	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM, firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu, firing_id_LS_GABA], ["HPC_PYR", "HPC_BAS", "HPC_OLM", "MS_GABA", "MS_ACh", "MS_Glu", "LS_GABA"]):
	    CC_Box(spike_id, filename)


