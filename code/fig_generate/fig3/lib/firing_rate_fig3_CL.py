import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"

def FR():

	loop = 400

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests
	
	plt.rcParams['figure.subplot.bottom'] = 0.15
	
	firing_id_HPC_PYR = [[] for i in range(5)]
	firing_id_HPC_BAS = [[] for i in range(5)]
	firing_id_HPC_OLM = [[] for i in range(5)]

	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200

	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	closed_delay = 10 # ms
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_HPC = np.loadtxt(f"./CL_delay{closed_delay}/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
		spike_HPC_PYR = spike_HPC[:, (spike_HPC[1] <= hpc_pyr - 1) & (tstart <= spike_HPC[0])]
		HPC_PYR_id = spike_HPC_PYR[1]

		spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1) & (tstart <= spike_HPC[0])]
		HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

		spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1) & (tstart <= spike_HPC[0])]
		HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas



		"""
		(Glu, GABA, ACh) = ( , , ) stim pattern
		1.csv (-, -, -)  2.csv (-, +, -)  3.csv (-, -, +)  4.csv (-, +, +)  5.csv (+, -, -)  6.csv (+, +, -)  7.csv (+, -, +)  8.csv (+, +, +) ......
		
		this time bar graph x-axis is (---, +--, -+-, --+, +++).
		
		"""

		# save spike_id in list of each activation(stimulation) pattern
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
		

	def Box(spike_id, filename):
		Hz_list = []     # Hz in each activation(stimulation) pattern
		
		for i in range(5):
			Hz = np.array([]) # Hz in the activation(stimulation) pattern
			spike_count_dict = Counter(spike_id[i])
			for id_count in spike_count_dict.values():
			    hz = (id_count/(loop//8)) / during  # divide id_count by (loop//8) means average
			    Hz = np.append(Hz, hz)
			if len(Hz) == 0:
				Hz = np.array([0])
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
		with open(f"./result/firingrate/fig3_CL_{filename}_MWU.csv", "w", newline = "") as f:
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
		colors = ["white", "gray", "gray", "gray", "gray"]
		bp = ax.boxplot((Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4]),
					sym = "",
					patch_artist = True,  # enable detail setting
					medianprops = dict(color = 'black', linewidth=1))
					
		for b, c in zip(bp['boxes'], colors):
			b.set(color = 'black', linewidth=1)
			b.set_facecolor(c)

		loc_x_list = [0, 0.3, 0.49, 0.7, 0.89]    # location of each * mark
		for m, loc_x in zip(mark_mwu, loc_x_list):
			ax.text(loc_x, 0.99, m, verticalalignment='top', transform=ax.transAxes)
		
		ax.set_xticklabels(["-\n-\n-", "+\n-\n-", "-\n+\n-", "-\n-\n+", "+\n+\n+"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		plt.ylabel("Firing rate (Hz)", fontsize = 18)
		plt.title(f"Closed-loop", fontsize = 18)
		plt.tick_params(labelsize=12)
		
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		
		#plt.show()
		plt.savefig(f"./result/firingrate/fig3_CL_Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./result/firingrate/fig3_CL_Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		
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
		
		with open(f"./result/firingrate/fig3_CL_{filename}_param.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)
		

        # 箱ひげ図の作図に必要なだけの5パターンの(---, +--, -+-, --+, +++)の各データ をcsvに書き出す。
		data = [Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4]]
		with open(f"fig3b_{filename[4:]}_CL.csv", 'w', newline='') as csvfile:
			csvwriter = csv.writer(csvfile)
			for row in data:
				csvwriter.writerow(row)




	for spike_id, filename in zip([firing_id_HPC_PYR, firing_id_HPC_BAS, firing_id_HPC_OLM], ["HPC_PYR", "HPC_BAS", "HPC_OLM"]):
	    Box(spike_id, filename)




