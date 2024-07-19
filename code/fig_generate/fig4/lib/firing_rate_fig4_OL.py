import pdb
import matplotlib.pyplot as plt
plt.rcParams["font.family"] = "Arial"
plt.rcParams["font.size"] = 18
plt.rcParams['figure.subplot.bottom'] = 0.20

def FR():
	loop = 400

	import numpy as np
	import matplotlib.pyplot as plt
	from collections import Counter
	from scipy import stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests
	
	firing_id_MS_GABA = [[] for i in range(8)]
	firing_id_MS_Glu = [[] for i in range(8)]
	firing_id_MS_ACh = [[] for i in range(8)]

	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55


	#************************************************************
	tstart = 1000    # ms  # from this time, count spike.
	tstop = 2000     # ms  # this tstop means the tstop of main_work.py
	#************************************************************
	during = (tstop - tstart) / 1000   # s



	for sim_id in range(1, loop + 1):
		# load spike data
		spike_MS = np.loadtxt("./OL/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")

		# In each area, get spike id
		spike_MS_GABA = spike_MS[:, (spike_MS[1] <= ms_gaba - 1) & (tstart <= spike_MS[0])]
		MS_GABA_id = spike_MS_GABA[1]

		spike_MS_ACh = spike_MS[:, (ms_gaba <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach - 1) & (tstart <= spike_MS[0])]
		MS_ACh_id = spike_MS_ACh[1] - ms_gaba

		spike_MS_Glu = spike_MS[:, (ms_gaba + ms_ach <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach  + ms_glu - 1) & (tstart <= spike_MS[0])]
		MS_Glu_id = spike_MS_Glu[1] - ms_gaba - ms_ach


		# save spike_id in list of each activation(stimulation) pattern
		for i in MS_GABA_id:
			firing_id_MS_GABA[7 -(sim_id - 1) % 8].append(i)
		for i in MS_Glu_id:
			firing_id_MS_Glu[7 - (sim_id - 1) % 8].append(i)
		for i in MS_ACh_id:
			firing_id_MS_ACh[7 - (sim_id - 1) % 8].append(i)


	def cumsum(nums):    
	    tmp_sum = 0
	    cum_sum = [0]

	    for i in nums:
	        tmp_sum += i
	        cum_sum.append(tmp_sum)

	    return cum_sum


	def Box(spike_id, filename):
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
		with open(f"./result/firingrate/fig4_OL_{filename}_MWU.csv", "w", newline = "") as f:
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
		plt.ylabel("Firing rate (Hz)")
		plt.title(f"Open-loop")
		
		plt.gca().spines['right'].set_visible(False)
		plt.gca().spines['top'].set_visible(False)
		
		#plt.show()
		plt.savefig(f"./result/firingrate/fig4_OL_Box_{filename}.svg", facecolor = "white", edgecolor = "coral")
		plt.savefig(f"./result/firingrate/fig4_OL_Box_{filename}.png", facecolor = "white", edgecolor = "coral")
		
		
		
		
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
		
		with open(f"./result/firingrate/fig4_OL_{filename}_param.csv", "w", newline = "") as f:
			csv.writer(f).writerow(Median)
			csv.writer(f).writerow(Q75)
			csv.writer(f).writerow(Q25)
			csv.writer(f).writerow(IQR)


	    # 箱ひげ図の作図に必要なだけの8パターンの各データ をcsvに書き出す。
		data = [Hz_list[0],Hz_list[1],Hz_list[2],Hz_list[3],Hz_list[4],Hz_list[5],Hz_list[6],Hz_list[7]]
		with open(f"fig4_{filename[3:]}_OL.csv", 'w', newline='') as csvfile:
			csvwriter = csv.writer(csvfile)
			for row in data:
				csvwriter.writerow(row)	



	#Box(firing_id_MS_GABA, "MS_GABA")  #test

	for spike_id, filename in zip([firing_id_MS_GABA, firing_id_MS_ACh, firing_id_MS_Glu], ["MS_GABA", "MS_ACh", "MS_Glu"]):
	    Box(spike_id, filename)

