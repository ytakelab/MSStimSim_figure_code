def CosSim():

	loop = 800
	cos_sim_HPC_MS = [[] for i in range(8)]
	cos_sim_HPC_LS = [[] for i in range(8)]
	cos_sim_MS_LS = [[] for i in range(8)]

	import numpy as np
	import matplotlib.pyplot as plt
	from sklearn.metrics.pairwise import cosine_similarity 
	import scipy.stats as stats
	import csv
	from statsmodels.sandbox.stats.multicomp import multipletests

	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200
	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55
	ls_gaba = 30

	
	for sim_id in range(1, loop + 1):

		spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
		HPC_time = spike_HPC[0]
		HPC_id = spike_HPC[1]


		spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
		MS_time = spike_MS[0]
		MS_id = spike_MS[1]


		spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")
		LS_time = spike_LS[0]
		LS_id = spike_LS[1]


		"""
		spike_HPC_PYR = spike_HPC[:, spike_HPC[1] <= hpc_pyr - 1]
		HPC_PYR_time = spike_HPC_PYR[0]
		HPC_PYR_id = spike_HPC_PYR[1]

		spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1)]
		HPC_BAS_time = spike_HPC_BAS[0]
		HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

		spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1)]
		HPC_OLM_time = spike_HPC_OLM[0]
		HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas

		spike_MS_GABA = spike_MS[:, spike_MS[1] <= ms_gaba - 1]
		MS_GABA_time = spike_MS_GABA[0]
		MS_GABA_id = spike_MS_GABA[1]

		spike_MS_ACh = spike_MS[:, (ms_gaba <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach - 1)]
		MS_ACh_time = spike_MS_ACh[0]
		MS_ACh_id = spike_MS_ACh[1] - ms_gaba

		spike_MS_Glu = spike_MS[:, (ms_gaba + ms_ach <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach  + ms_glu - 1)]
		MS_Glu_time = spike_MS_Glu[0]
		MS_Glu_id = spike_MS_Glu[1] - ms_gaba - ms_ach

		spike_LS_GABA = spike_LS[:, spike_LS[1] <= ls_gaba - 1]
		LS_GABA_time = spike_LS_GABA[0]
		LS_GABA_id = spike_LS_GABA[1]
		"""


		#************************************************************
		pattern_areaA = [("HPC", 1200, HPC_time, HPC_id), ("HPC", 1200, HPC_time, HPC_id), ("MS", 105, MS_time, MS_id)]
		pattern_areaB = [("MS", 105, MS_time, MS_id), ("LS", 30, LS_time, LS_id), ("LS", 30, LS_time, LS_id)]


		tstart = 200    # ms
		tstop = 1200    # ms

		segment = 100   # ms


		#area_A = "HPC_PYR"
		#ncells_A = 800
		#time_A = HPC_PYR_time
		#id_A = HPC_PYR_id

		#area_B = "MS"
		#ncells_B = 105
		#time_B = MS_time
		#id_B = MS_id


		padding_type = "left"

		#************************************************************


		for a, b in zip(pattern_areaA, pattern_areaB):
			area_A, ncells_A, time_A, id_A = a
			area_B, ncells_B, time_B, id_B = b


			# spike count in segment
			def spike_count_inseg(area_time, area_id, ncells): 

				spike_count_array = np.zeros(((tstop - tstart) // segment  , ncells))
				row = 0

				for seg_time in range(tstart, tstop, segment):

					index_in_seg = np.where((seg_time <= area_time) & (area_time < seg_time + segment))[0]
					id_in_seg = area_id[min(index_in_seg) : max(index_in_seg) + 1]

					for cell_id in range(ncells):
						spike_count_array[row][cell_id] = np.count_nonzero(id_in_seg == cell_id)

					row += 1


				return spike_count_array


			spike_count_A = spike_count_inseg(time_A, id_A, ncells_A)
			spike_count_B = spike_count_inseg(time_B, id_B, ncells_B)


			# zero padding
			def padding(spike_count, type, dif):
				if type == "left":
					return np.insert(spike_count, 0, np.zeros((dif, 1)), axis = 1)

				elif type == "right":
					return np.insert(spike_count, spike_count.shape[1], np.zeros((dif, 1)), axis = 1)

				elif type == "center":
					if dif % 2 == 0:
						spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
						spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2, 1)), axis = 1)

					elif dif % 2 == 1:
						spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
						spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2 + 1, 1)), axis = 1)

					return spike_count


			if ncells_A < ncells_B:
				spike_count_A = padding(spike_count_A, padding_type, ncells_B - ncells_A) 

			elif ncells_B < ncells_A:
				spike_count_B = padding(spike_count_B, padding_type, ncells_A - ncells_B)   


			# Cosine similarity
			cos_sim_list = []
			for i in range((tstop - tstart) // segment):
				cos_sim = cosine_similarity(spike_count_A[i].reshape(1, max(ncells_A, ncells_B)) , spike_count_B[i].reshape(1, max(ncells_A, ncells_B))) 
				cos_sim_list.append(cos_sim[0][0])


			# record value of cos_sim in each projection pattern
			if area_A == "HPC" and area_B == "MS":
				cos_sim_HPC_MS[(sim_id - 1) % 8].append(np.mean(cos_sim_list))
			elif area_A == "HPC" and area_B == "LS":
				cos_sim_HPC_LS[(sim_id - 1) % 8].append(np.mean(cos_sim_list))
			elif area_A == "MS" and area_B == "LS":
				cos_sim_MS_LS[(sim_id - 1) % 8].append(np.mean(cos_sim_list))
	


	#calculate mean and SD
	HPC_MS_mean = [np.mean(cos_sim_HPC_MS[i]) for i in range(8)]
	HPC_LS_mean = [np.mean(cos_sim_HPC_LS[i]) for i in range(8)]
	MS_LS_mean = [np.mean(cos_sim_MS_LS[i]) for i in range(8)]

	HPC_MS_std = [np.std(cos_sim_HPC_MS[i]) for i in range(8)]
	HPC_LS_std = [np.std(cos_sim_HPC_LS[i]) for i in range(8)]
	MS_LS_std = [np.std(cos_sim_MS_LS[i]) for i in range(8)]
	
	error_bar_set = dict(lw = 1, capthick = 1, capsize = 20)
	

	# t-test and bonfferoni
	p_value_HPC_MS = []
	p_value_HPC_LS = []
	p_value_MS_LS = []
	
	def t_test(p_value_list, cos_sim_list):
		for i in range(1, 8):
			p_value_list.append(stats.ttest_ind(cos_sim_list[0], cos_sim_list[i])[1])
	
	def bonferroni(p_value_list):
		result = multipletests(p_value_list, method = "bonferroni")
		return result[1]  # this is np.array consisted of p-value(after bonferroni)

	t_test(p_value_HPC_MS, cos_sim_HPC_MS)
	t_test(p_value_HPC_LS, cos_sim_HPC_LS)
	t_test(p_value_MS_LS, cos_sim_MS_LS)
	
	p_HPC_MS_bon = bonferroni(p_value_HPC_MS)    # p-value of after bonferroni test (HPC_MS) 
	p_HPC_LS_bon = bonferroni(p_value_HPC_LS)
	p_MS_LS_bon = bonferroni(p_value_MS_LS)

	with open(f"./tmp/cos_sim/HPC_MS_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_HPC_MS_bon)
	with open(f"./tmp/cos_sim/HPC_LS_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_HPC_LS_bon)
	with open(f"./tmp/cos_sim/MS_LS_ttest.csv", "w", newline = "") as f:
		csv.writer(f).writerow(p_MS_LS_bon)


	# prepare * mark according to p-value
	def prepare_mark(p_value_list):
		mark = []
		for p in p_value_list:
			if p <= 0.001:
				mark.append("*\n*\n*")
			elif p <= 0.01:
				mark.append("*\n*")
			elif p <= 0.05:
				mark.append("*")
			else:
				mark.append("")
		
		return mark
	
	mark_hm = prepare_mark(p_HPC_MS_bon)
	mark_hl = prepare_mark(p_HPC_LS_bon)
	mark_ml = prepare_mark(p_MS_LS_bon)



	# depict bar graph
	def depict_bar(mean, std, filename, mark):
		fig, ax = plt.subplots()
		x = np.arange(8)
		label = np.array(["+\n+\n+", "+\n-\n+", "+\n+\n-", "+\n-\n-", "-\n+\n+", "-\n-\n+", "-\n+\n-", "-\n-\n-"])
		ax.text(-0.1, -0.02, "Glu\nGABA\nACh", verticalalignment='top', transform=ax.transAxes)
		
		y = np.array([mean[i] for i in range(8)])
		e = np.array([std[i] for i in range(8)])
		plt.bar(x, y, 
		        yerr = e, 
		        tick_label = label,
		        error_kw = error_bar_set,
		        align = "center" )
		
		loc_x = 0.95    # location of * mark
		loc_y = (max(y) + max(e)) * 1.025    # location of * mark
		for m in mark:
			plt.text(loc_x, loc_y, m)
			loc_x += 1
		
		y_height = (max(y) + max(e)) * 1.2   # y_axis limit
		plt.ylim(0, y_height)
		
		plt.title(f"Cosine similarity({filename})  n = {loop//8}  (mean±SD)", size = 10, y = 1.0)
		plt.ylabel("mean of cosine similarity")
		plt.savefig(f"./tmp/cos_sim/{filename}.png", facecolor = "azure", edgecolor = "coral")
		#plt.show()
		plt.close()
		
	depict_bar(HPC_MS_mean, HPC_MS_std, "HPC_MS", mark_hm)
	depict_bar(HPC_LS_mean, HPC_LS_std, "HPC_LS", mark_hl)
	depict_bar(MS_LS_mean, MS_LS_std, "MS_LS", mark_ml)







def CosSim_TimeDif():
	
	import numpy as np
	import matplotlib.pyplot as plt
	from sklearn.metrics.pairwise import cosine_similarity 
	
	hpc_pyr = 800
	hpc_bas = 200
	hpc_olm = 200
	ms_gaba = 15
	ms_ach = 35
	ms_glu = 55
	ls_gaba = 30
	
	
	sim_id = 1    # only one loop simulation with Glu, GABA, ACh = (1, 1, 1)

	spike_HPC = np.loadtxt("./tmp/spike/" + f"spike_HPC{sim_id}.csv", delimiter = ",")
	HPC_time = spike_HPC[0]
	HPC_id = spike_HPC[1]


	spike_MS = np.loadtxt("./tmp/spike/" + f"spike_MS{sim_id}.csv", delimiter = ",")
	MS_time = spike_MS[0]
	MS_id = spike_MS[1]


	spike_LS = np.loadtxt("./tmp/spike/" + f"spike_LS{sim_id}.csv", delimiter = ",")
	LS_time = spike_LS[0]
	LS_id = spike_LS[1]


	"""
	spike_HPC_PYR = spike_HPC[:, spike_HPC[1] <= hpc_pyr - 1]
	HPC_PYR_time = spike_HPC_PYR[0]
	HPC_PYR_id = spike_HPC_PYR[1]

	spike_HPC_BAS = spike_HPC[:, (hpc_pyr <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas - 1)]
	HPC_BAS_time = spike_HPC_BAS[0]
	HPC_BAS_id = spike_HPC_BAS[1] - hpc_pyr

	spike_HPC_OLM = spike_HPC[:, (hpc_pyr + hpc_bas <= spike_HPC[1]) & (spike_HPC[1] <= hpc_pyr + hpc_bas + hpc_olm - 1)]
	HPC_OLM_time = spike_HPC_OLM[0]
	HPC_OLM_id = spike_HPC_OLM[1] - hpc_pyr - hpc_bas

	spike_MS_GABA = spike_MS[:, spike_MS[1] <= ms_gaba - 1]
	MS_GABA_time = spike_MS_GABA[0]
	MS_GABA_id = spike_MS_GABA[1]

	spike_MS_ACh = spike_MS[:, (ms_gaba <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach - 1)]
	MS_ACh_time = spike_MS_ACh[0]
	MS_ACh_id = spike_MS_ACh[1] - ms_gaba

	spike_MS_Glu = spike_MS[:, (ms_gaba + ms_ach <= spike_MS[1]) & (spike_MS[1] <= ms_gaba + ms_ach  + ms_glu - 1)]
	MS_Glu_time = spike_MS_Glu[0]
	MS_Glu_id = spike_MS_Glu[1] - ms_gaba - ms_ach

	spike_LS_GABA = spike_LS[:, spike_LS[1] <= ls_gaba - 1]
	LS_GABA_time = spike_LS_GABA[0]
	LS_GABA_id = spike_LS_GABA[1]
	"""


	#************************************************************
	pattern_areaA = [("HPC", 1200, HPC_time, HPC_id), ("HPC", 1200, HPC_time, HPC_id), ("MS", 105, MS_time, MS_id)]
	pattern_areaB = [("MS", 105, MS_time, MS_id), ("LS", 30, LS_time, LS_id), ("LS", 30, LS_time, LS_id)]


	tstart = 1000   # ms    # from this time, caluculate values of cosine_simularity
	tstop = 9000    # ms

	segment = 10   # ms


	#area_A = "HPC_PYR"
	#ncells_A = 800
	#time_A = HPC_PYR_time
	#id_A = HPC_PYR_id

	#area_B = "MS"
	#ncells_B = 105
	#time_B = MS_time
	#id_B = MS_id


	padding_type = "left"

	#************************************************************


	for a, b in zip(pattern_areaA, pattern_areaB):
		area_A, ncells_A, time_A, id_A = a
		area_B, ncells_B, time_B, id_B = b


		# spike count in segment
		def spike_count_inseg(area_time, area_id, ncells): 

			spike_count_array = np.zeros(((tstop - tstart) // segment  , ncells))
			row = 0

			for seg_time in range(tstart, tstop, segment):

				index_in_seg = np.where((seg_time <= area_time) & (area_time < seg_time + segment))[0]
				
				if len(index_in_seg) == 0:
					id_in_seg = np.array([])
				else:
					id_in_seg = area_id[min(index_in_seg) : max(index_in_seg) + 1]

				for cell_id in range(ncells):
					spike_count_array[row][cell_id] = np.count_nonzero(id_in_seg == cell_id)

				row += 1


			return spike_count_array


		spike_count_A = spike_count_inseg(time_A, id_A, ncells_A)
		spike_count_B = spike_count_inseg(time_B, id_B, ncells_B)


		# zero padding
		def padding(spike_count, type, dif):
			if type == "left":
				return np.insert(spike_count, 0, np.zeros((dif, 1)), axis = 1)

			elif type == "right":
				return np.insert(spike_count, spike_count.shape[1], np.zeros((dif, 1)), axis = 1)

			elif type == "center":
				if dif % 2 == 0:
					spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
					spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2, 1)), axis = 1)

				elif dif % 2 == 1:
					spike_count = np.insert(spike_count, 0, np.zeros((dif // 2, 1)), axis = 1)
					spike_count = np.insert(spike_count, spike_count.shape[1], np.zeros((dif // 2 + 1, 1)), axis = 1)

				return spike_count


		if ncells_A < ncells_B:
			spike_count_A = padding(spike_count_A, padding_type, ncells_B - ncells_A) 

		elif ncells_B < ncells_A:
			spike_count_B = padding(spike_count_B, padding_type, ncells_A - ncells_B)   


		# Cosine similarity
		cos_sim_timelag = [[] for i in range((tstop - tstart) * 2 // segment - 1)]  # values of cos_sim in each time lag
		for index_A in range((tstop - tstart) // segment):
			for index_B in range((tstop - tstart) // segment):
				cos_sim = cosine_similarity(spike_count_A[index_A].reshape(1, max(ncells_A, ncells_B)) , spike_count_B[index_B].reshape(1, max(ncells_A, ncells_B))) 
				cos_sim_timelag[(index_B - index_A) + ((tstop - tstart) // segment - 1)].append(cos_sim[0][0])
		
		# calculate mean values
		mean_values = [np.mean(cos_sim_list) for cos_sim_list in cos_sim_timelag]   # mean values of cosine simularity in each time lag

		# depict graph
		timelag = [t for t in range (-((tstop - tstart) // segment - 1) * segment,  ((tstop - tstart) // segment - 1) * segment + segment, segment)]	
		plt.plot(timelag, mean_values)
		plt.xlabel("time lag (ms)")
		plt.ylabel("mean values of cosine simularity")
		plt.title(f"Cosine Similarity in Time Difference  {area_A} - {area_B}   time_segment = {segment}(ms)", x = 0.5, y = 1.05)
		plt.savefig(f"./tmp/cos_sim/timedif_{area_A}_{area_B}_seg{segment}.png", facecolor = "azure", edgecolor = "coral")
		#plt.show()
		plt.close()

